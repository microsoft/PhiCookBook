# Inicio rápido de Phi con Microsoft Foundry y el SDK de OpenAI

Realiza solicitudes de chat básicas, de varios turnos y con transmisión en streaming mediante Microsoft Foundry Models, o usa Microsoft Foundry Local en tu dispositivo.

Estos ejemplos usaban anteriormente GitHub Models, que se retiró en julio de 2026.

## Configurar el proveedor

Completa primero la [configuración compartida de Foundry](../../code/README-foundry.md). Abarca los requisitos previos de suscripción y proyecto de Azure, las implementaciones, RBAC de **Cognitive Services OpenAI User**, `az login`, la instalación local y el hardware. Establece `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` y las variables de implementación en el entorno del proceso antes de iniciar los ejemplos.

Usa el punto de conexión del recurso `/openai/v1/` para la inferencia en la nube. Esta versión de la API forma parte de la URL; no agregues un parámetro de consulta `api-version` con fecha. Para la inferencia local, copia de la CLI el punto de conexión público `/v1/` y el identificador completo del modelo cargado.

## Python

Desde la raíz del repositorio, instala las dependencias con versiones fijadas y habilita la importación del módulo auxiliar compartido:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

En bash, usa `export PYTHONPATH="$PWD/code"`. Guarda cada fragmento como `sample.py` y ejecuta `python sample.py` desde esta terminal.

### Realizar una solicitud básica

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### Continuar una conversación

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### Recibir una respuesta en streaming

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript y TypeScript

Usa la [factoría de clientes de TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) probada para aplicar la misma selección de proveedor y autenticación. En la [carpeta de la extensión](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), ejecuta:

```powershell
npm ci
npm run compile-tests
```

Guarda este ejemplo de JavaScript como `sample.cjs` en esa carpeta y ejecuta `node sample.cjs` desde la terminal donde configuraste las variables de entorno:

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

La factoría usa los paquetes `openai` y `@azure/identity` con versiones fijadas. No carga `.env` automáticamente fuera del depurador de VS Code. Consulta el [README de la extensión](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) para ejecutar el participante completo de Copilot Chat.

## REST

Para la inferencia en la nube, usa de forma predeterminada un token de Entra de corta duración. En bash, con la CLI de Azure instalada y una sesión iniciada:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Para un chat de varios turnos, envía los mensajes del usuario y del asistente de la conversación como se muestra en el ejemplo de Python. Para recibir la respuesta en streaming, agrega `"stream": true` al cuerpo JSON y usa `curl --no-buffer`.

Para usar la alternativa explícita de clave de API, sustituye el encabezado de portador por `-H "api-key: $FOUNDRY_API_KEY"`. No imprimas tokens ni habilites el seguimiento de comandos de la shell. Para la inferencia local, usa `FOUNDRY_LOCAL_ENDPOINT` y `FOUNDRY_LOCAL_MODEL` y omite por completo el encabezado de autenticación.

## Uso responsable y referencias

La salida del modelo puede ser incorrecta. Revisa el contenido generado y configura los filtros de contenido de la implementación en la nube según tus requisitos.

- [Patrones actuales de migración del SDK de OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Punto de conexión, control de versiones, ámbito del token y RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Comando de token de la CLI de Azure](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Comandos de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->