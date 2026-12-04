"""Shared OpenAI client configuration for the migrated Foundry samples."""

import os
from collections.abc import Callable, Mapping
from urllib.parse import urlsplit

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI


def create_model_client(
    *, vision: bool = False, env: Mapping[str, str] | None = None
) -> tuple[OpenAI, str]:
    """Use Entra ID by default; local inference never uses cloud credentials."""
    env = os.environ if env is None else env

    def required(name: str) -> str:
        value = env.get(name, "").strip()
        if not value:
            raise ValueError(f"Set {name} before running the sample.")
        return value

    provider = env.get("MODEL_PROVIDER", "foundry")
    if provider not in ("foundry", "foundry-local"):
        raise ValueError("MODEL_PROVIDER must be foundry or foundry-local.")
    local = provider == "foundry-local"
    endpoint_name = "FOUNDRY_LOCAL_ENDPOINT" if local else "FOUNDRY_ENDPOINT"
    endpoint = required(endpoint_name)
    url = urlsplit(endpoint)
    if url.username or url.password or url.query or url.fragment:
        raise ValueError(f"{endpoint_name} must not contain credentials, query or fragment.")
    if local:
        if url.scheme != "http" or url.hostname not in ("localhost", "127.0.0.1", "::1"):
            raise ValueError("FOUNDRY_LOCAL_ENDPOINT must be an HTTP loopback URL.")
        model_name = "FOUNDRY_LOCAL_VISION_MODEL" if vision else "FOUNDRY_LOCAL_MODEL"
    else:
        if url.scheme != "https" or not (url.hostname or "").endswith(
            (".openai.azure.com", ".services.ai.azure.com")
        ):
            raise ValueError("FOUNDRY_ENDPOINT must be an HTTPS Microsoft Foundry resource URL.")
        model_name = "FOUNDRY_VISION_DEPLOYMENT" if vision else "FOUNDRY_MODEL_DEPLOYMENT"
    if url.path.rstrip("/") != ("/v1" if local else "/openai/v1"):
        raise ValueError(f"{endpoint_name} has an incorrect v1 API path.")
    model = required(model_name)

    api_key: str | Callable[[], str] = "local-not-used"
    if not local:
        auth = env.get("FOUNDRY_AUTH", "entra")
        if auth == "entra":
            api_key = get_bearer_token_provider(
                DefaultAzureCredential(), "https://ai.azure.com/.default"
            )
        elif auth == "api-key":
            api_key = required("FOUNDRY_API_KEY")
        else:
            raise ValueError("FOUNDRY_AUTH must be entra or api-key.")
    return OpenAI(base_url=endpoint.rstrip("/") + "/", api_key=api_key), model
