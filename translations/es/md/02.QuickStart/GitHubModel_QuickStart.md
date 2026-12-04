## Modelos de GitHub (retirados) - Inicio rápido de Phi con el SDK de OpenAI

> [!IMPORTANT]
> **Los modelos de GitHub fueron retirados el 30 de julio de 2026** ([registro de cambios de GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). El entorno de pruebas, catálogo de modelos y la API de inferencia ya no están disponibles, por lo que los antiguos puntos finales `https://models.inference.ai.azure.com` y `https://models.github.ai/inference` ya no funcionan. El SDK beta de Azure AI Inference (`azure-ai-inference`) que usaban versiones anteriores de esta página también fue [retirado el 26 de agosto de 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Los ejemplos a continuación ahora usan el [SDK de OpenAI](https://github.com/openai/openai-python) contra un punto final compatible con OpenAI. Puedes usar cualquiera de:
> - **Microsoft Foundry** (en la nube, requiere suscripción a Azure): despliega un modelo Phi y usa `https://<resource>.openai.azure.com/openai/v1/`. Consulta [Introducción a Microsoft Foundry](./AzureAIFoundry_QuickStart.md) y [Migrar del SDK de Azure AI Inference al SDK de OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (se ejecuta en tu propio dispositivo, no requiere suscripción a Azure): consulta [Phi en Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Configuración

Los ejemplos leen tres variables de entorno:

| Variable | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (obtén el puerto de `foundry server status`) |
| `OPENAI_API_KEY` | La clave API de tu recurso Foundry | Cualquier valor no vacío, por ejemplo `none` |
| `MODEL` | El nombre de tu despliegue, por ejemplo un despliegue de `Phi-4-mini-instruct` | El ID del modelo que muestra `foundry model list --loaded --verbose`, después de iniciar un modelo como `foundry run phi-4-mini` |

Si usas bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Si usas powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Si usas el símbolo del sistema de Windows:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Para usar Microsoft Entra ID en lugar de una clave API con Microsoft Foundry, consulta la [guía de migración](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Ejemplo en Python

### Instalar dependencias
Instala el SDK de OpenAI usando pip:

```
pip install openai
```
### Ejecutar un ejemplo básico de código

Este ejemplo demuestra una llamada básica a la API de chat completions. La llamada es síncrona.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    model=os.environ["MODEL"],
    temperature=1.,
    max_tokens=1000,
    top_p=1.
)

print(response.choices[0].message.content)
```

### Ejecutar una conversación de múltiples turnos

Este ejemplo demuestra una conversación de múltiples turnos con la API de chat completions. Al usar el modelo para una aplicación de chat, deberás gestionar el historial de esa conversación y enviar los mensajes más recientes al modelo.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]

response = client.chat.completions.create(messages=messages, model=os.environ["MODEL"])

print(response.choices[0].message.content)
```

### Transmitir la salida

Para una mejor experiencia de usuario, querrás transmitir la respuesta del modelo para que el primer token aparezca pronto y evites esperar respuestas largas.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    stream=True,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Give me 5 good reasons why I should exercise every day."},
    ],
    model=os.environ["MODEL"],
)

for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")

client.close()
```
## JavaScript 

### Instalar dependencias

Instala Node.js, luego abre un terminal en tu carpeta y ejecuta:

```
npm install openai
```

Para cada uno de los fragmentos de código a continuación, copia el contenido en un archivo sample.mjs y ejecuta con node sample.mjs.

### Ejecutar un ejemplo básico de código

Este ejemplo demuestra una llamada básica a la API de chat completions.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" }
  ],
  model: process.env["MODEL"],
  temperature: 1.,
  max_tokens: 1000,
  top_p: 1.
});

console.log(response.choices[0].message.content);
```

### Ejecutar una conversación de múltiples turnos

Este ejemplo demuestra una conversación de múltiples turnos con la API de chat completions. Al usar el modelo para una aplicación de chat, deberás gestionar el historial de esa conversación y enviar los mensajes más recientes al modelo.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" },
    { role: "assistant", content: "The capital of France is Paris." },
    { role: "user", content: "What about Spain?" },
  ],
  model: process.env["MODEL"],
});

for (const choice of response.choices) {
  console.log(choice.message.content);
}
```

### Transmitir la salida
Para una mejor experiencia de usuario, querrás transmitir la respuesta del modelo para que el primer token aparezca pronto y evites esperar respuestas largas.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const stream = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Give me 5 good reasons why I should exercise every day." },
  ],
  model: process.env["MODEL"],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
```

## REST 

### Ejecutar un ejemplo básico de código

Pega lo siguiente en una terminal bash. Microsoft Foundry lee la clave desde el encabezado `api-key`; Foundry Local lo ignora.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Ejecutar una conversación de múltiples turnos

Llama a la API de chat completions y pasa el historial del chat:

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            },
            {
                "role": "assistant",
                "content": "The capital of France is Paris."
            },
            {
                "role": "user",
                "content": "What about Spain?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Transmitir la salida

Este es un ejemplo de cómo llamar al punto final y transmitir la respuesta.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Give me 5 good reasons why I should exercise every day."
            }
        ],
        "stream": true,
        "model": "'"$MODEL"'"
    }'
```

### Divulgaciones

Recuerda que al interactuar con un modelo estás experimentando con IA, por lo que pueden ocurrir errores en el contenido.

Si usas Microsoft Foundry, configura los filtros de contenido de tu despliegue según tus requerimientos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->