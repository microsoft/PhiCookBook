import contextlib
import io
import json
import os
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from foundry_client import create_model_client


class FoundryClientTests(unittest.TestCase):
    def setUp(self):
        self.cloud = {
            "FOUNDRY_ENDPOINT": "https://example.openai.azure.com/openai/v1/",
            "FOUNDRY_MODEL_DEPLOYMENT": "text-deployment",
            "FOUNDRY_VISION_DEPLOYMENT": "vision-deployment",
        }
        self.local = {
            "MODEL_PROVIDER": "foundry-local",
            "FOUNDRY_LOCAL_ENDPOINT": "http://127.0.0.1:12345/v1",
            "FOUNDRY_LOCAL_MODEL": "loaded-model-id",
            "FOUNDRY_API_KEY": "must-not-be-sent-locally",
        }

    @patch("foundry_client.get_bearer_token_provider")
    @patch("foundry_client.DefaultAzureCredential")
    def test_entra_default_ignores_available_key(self, credential, token_provider):
        token_provider.return_value = lambda: "test-token"
        with patch("foundry_client.OpenAI") as client:
            _, model = create_model_client(env={**self.cloud, "FOUNDRY_API_KEY": "unused"})
            self.assertEqual(model, "text-deployment")
            token_provider.assert_called_once_with(
                credential.return_value, "https://ai.azure.com/.default"
            )
            self.assertIs(client.call_args.kwargs["api_key"], token_provider.return_value)

    def test_explicit_key_and_vision_deployment(self):
        with patch("foundry_client.OpenAI") as client:
            _, model = create_model_client(
                vision=True,
                env={**self.cloud, "FOUNDRY_AUTH": "api-key", "FOUNDRY_API_KEY": "test-key"},
            )
            self.assertEqual(model, "vision-deployment")
            self.assertEqual(client.call_args.kwargs["api_key"], "test-key")
        with self.assertRaisesRegex(ValueError, "FOUNDRY_API_KEY"):
            create_model_client(env={**self.cloud, "FOUNDRY_AUTH": "api-key"})

    @patch("foundry_client.DefaultAzureCredential")
    def test_local_never_uses_cloud_credentials(self, credential):
        with patch("foundry_client.OpenAI") as client:
            _, model = create_model_client(env=self.local)
            self.assertEqual(model, "loaded-model-id")
            self.assertEqual(client.call_args.kwargs["api_key"], "local-not-used")
            credential.assert_not_called()
        with self.assertRaisesRegex(ValueError, "FOUNDRY_LOCAL_VISION_MODEL"):
            create_model_client(vision=True, env=self.local)

    def test_rejects_bad_provider_and_unsafe_endpoints(self):
        for overrides in (
            {"MODEL_PROVIDER": "typo"},
            {"FOUNDRY_ENDPOINT": "http://example.openai.azure.com/openai/v1/"},
            {"FOUNDRY_ENDPOINT": "https://example.org/openai/v1/"},
            {"FOUNDRY_ENDPOINT": "https://example.openai.azure.com/models"},
            {"FOUNDRY_ENDPOINT": "https://user:secret@example.openai.azure.com/openai/v1/"},
            {"FOUNDRY_AUTH": "typo"},
        ):
            with self.subTest(overrides=overrides), self.assertRaises(ValueError):
                create_model_client(env={**self.cloud, **overrides})
        with self.assertRaisesRegex(ValueError, "loopback"):
            create_model_client(env={**self.local, "FOUNDRY_LOCAL_ENDPOINT": "http://example.org/v1"})

    def test_rag_sections_keep_their_own_client_and_deployment(self):
        path = Path(__file__).parent / "06.E2E" / "E2E_Phi-4-RAG-Azure-AI-Search.ipynb"
        notebook = json.loads(path.read_text(encoding="utf-8"))
        text_client, vision_client = Mock(), Mock()
        reply = SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="answer"))])
        text_client.chat.completions.create.return_value = reply
        vision_client.chat.completions.create.return_value = reply
        settings = {"AZURE_SEARCH_ENDPOINT": "https://example.search.windows.net", "AZURE_SEARCH_INDEX": "index"}
        namespace = {}
        with (
            patch("foundry_client.create_model_client", side_effect=[
                (text_client, "text-deployment"), (vision_client, "vision-deployment"),
            ]),
            patch("azure.search.documents.SearchClient") as search,
            patch.dict(os.environ, settings),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            search.return_value.search.return_value = [{"content": "retrieved context"}]
            for index in (3, 5):
                exec("".join(notebook["cells"][index]["source"]), namespace)
            # Run text again after the vision setup to catch shared-global regressions.
            namespace["generate_rag_response"]("What is the capital of France?")
        self.assertEqual(text_client.chat.completions.create.call_args.kwargs["model"], "text-deployment")
        self.assertEqual(vision_client.chat.completions.create.call_args.kwargs["model"], "vision-deployment")
        self.assertIn("retrieved context", text_client.chat.completions.create.call_args.kwargs["messages"][0]["content"])


if __name__ == "__main__":
    unittest.main()
