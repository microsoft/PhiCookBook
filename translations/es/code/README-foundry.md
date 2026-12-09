# Ejecutar los ejemplos de Phi migrados con Microsoft Foundry

Estos ejemplos usan el SDK de OpenAI con Microsoft Foundry Models de forma predeterminada, o Microsoft Foundry Local en tu dispositivo. Esta colección de ejemplos usaba anteriormente GitHub Models, que se retiró en julio de 2026.

## Configurar la inferencia en la nube

1. Usa una suscripción de Azure y crea un recurso y un proyecto en [Microsoft Foundry](https://ai.azure.com). Sigue [Implementar modelos de Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) para implementar un modelo de chat. Implementa también un modelo compatible con imágenes para los ejemplos de visión.
2. Pide al administrador del recurso que conceda a tu identidad **Cognitive Services OpenAI User** en el recurso para el punto de conexión OpenAI v1, como se describe en los [requisitos previos de v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). El acceso al proyecto por sí solo no es suficiente para la inferencia a nivel de recurso.
3. Instala la [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) e inicia sesión con `az login`. Selecciona la suscripción que contiene el recurso con `az account set --subscription <subscription-id>`.
4. Copia el punto de conexión del recurso compatible con OpenAI desde los detalles de la implementación. Usa `https://<resource>.openai.azure.com/openai/v1/` o `https://<resource>.services.ai.azure.com/openai/v1/`, no una URL de proyecto ni un punto de conexión de inferencia heredado.
5. En la terminal desde la que iniciarás el servidor de notebooks o VS Code, establece las siguientes variables. Sustituye los marcadores de posición por los nombres de tu recurso y tus implementaciones.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

En bash, usa `export NAME="value"` para las mismas variables. Las funciones auxiliares usan `DefaultAzureCredential` y un proveedor de tokens que los actualiza con `https://ai.azure.com/.default`. La [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) incluye su versión en la URL: no se necesita un parámetro de consulta `api-version` con fecha.

Si tu entorno requiere una clave, establece explícitamente `FOUNDRY_AUTH=api-key` y proporciona `FOUNDRY_API_KEY` mediante el entorno del proceso o un almacén de secretos. Una clave presente nunca reemplaza automáticamente a Entra ID. No incluyas claves en la configuración de VS Code, notebooks, celdas de salida ni en el control de versiones. La [plantilla de entorno](../../../code/.env.sample) solo contiene marcadores de posición; Python lee variables del proceso, no archivos `.env` de forma automática.

## Elegir el modelo equivalente

Los nombres de implementación los eliges tú; no son identificadores del catálogo. La disponibilidad y los tipos de implementación varían según la región; comprueba que la implementación seleccionada exponga la API Chat Completions v1 antes de ejecutar un ejemplo.

| Modelo anterior | Implementación en la nube que se debe configurar | Opción local |
|---|---|---|
| `Phi-3.5-mini-instruct` | Una implementación de `Phi-4-mini-instruct` o un equivalente compatible de chat de texto | Alias de `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Una implementación de `Phi-4-multimodal-instruct` o un equivalente compatible que admita imágenes de entrada | Un modelo de visión configurado explícitamente, como `qwen3.5-9b` si figura como compatible con visión |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Una implementación del modelo de razonamiento correspondiente | Un modelo de razonamiento del catálogo; `phi-4-mini` es solo una referencia de instrucciones, no un sustituto equivalente para razonamiento |

El [catálogo de modelos de Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) documenta las capacidades de entrada de Phi. Los modelos que solo admiten texto no pueden sustituir a los modelos de visión. El ejemplo de Copilot no tiene herramientas de llamada a funciones: `/gen` y `/image` envían solicitudes de chat, mientras que `/help` sigue usando la API de modelos de lenguaje de VS Code Copilot.

> [!IMPORTANT]
> Consulta el [calendario de retirada de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) antes de preparar un taller. Según la comprobación del 4 de diciembre de 2026, está previsto que las ofertas de Phi-4 en la nube indicadas se retiren el 17 de enero de 2027. Estas asignaciones describen las capacidades actuales, no una disponibilidad indefinida. La alternativa sugerida de Managed Compute no es un punto de conexión resource-v1 directamente intercambiable para esta factoría. Selecciona una implementación en la nube disponible y compatible o usa Foundry Local, y vuelve a validar las capacidades del modelo antes del taller.

<a id="set-up-local-inference"></a>

## Configurar la inferencia local

Sigue la [referencia de la CLI de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). En Windows, instala con `winget install Microsoft.FoundryLocal` y vuelve a abrir la terminal. En macOS con Apple Silicon, usa `brew tap microsoft/foundrylocal` seguido de `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

También puedes usar `foundry run phi-4-mini` para descargar e iniciar un chat interactivo. La CLI actual usa `foundry model load` para la inferencia del servidor; no existe ningún comando `foundry model run`. Copia la URL pública de la API y el identificador completo del modelo cargado, incluido cualquier sufijo de versión, en lugar de pasar el alias al SDK de OpenAI.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

El punto de conexión debe ser HTTP de bucle local. Las solicitudes locales usan una clave ficticia del SDK y nunca envían credenciales de la nube ni recurren a ella de forma silenciosa. No se necesita una suscripción de Azure para la inferencia de modelos locales.

Para `/image` o un notebook de visión, examina primero `foundry model info qwen3.5-9b`. Si el catálogo indica compatibilidad con visión y tu hardware puede cargar el modelo, ejecuta `foundry model load qwen3.5-9b` y establece `FOUNDRY_LOCAL_VISION_MODEL` con su identificador completo una vez cargado. Sin esta variable, las solicitudes de imagen fallan con un error de configuración. Un modelo Phi que solo admite texto no sustituye a uno capaz de comprender imágenes.

### Hardware

Usa un dispositivo compatible con Windows x64/Arm64 o macOS con Apple Silicon. Una variante de CPU compatible no requiere una GPU ni una NPU dedicadas; consulta los [requisitos previos de Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Para este taller, prevé **16 GB de RAM del sistema** y suficiente espacio libre en disco para el modelo y el entorno de ejecución seleccionados. Esta es una recomendación para el ejemplo, no un mínimo certificado por el fabricante. El catálogo consultado incluye una descarga de Phi-4-mini para CPU de aproximadamente 4,8 GB y una de Qwen3.5-9B para CUDA de aproximadamente 7 GB. Para una prueba básica de menor tamaño y solo texto, la variante `qwen2.5-0.5b-instruct-generic-cpu:4` ocupa aproximadamente 822 MB y evita dependencias de controladores de GPU; no es equivalente a Phi ni ofrece la misma calidad de razonamiento. El tamaño de descarga no representa el uso máximo de RAM o VRAM: la longitud del contexto, las imágenes de entrada y el proveedor de ejecución añaden sobrecarga. Las páginas oficiales no especifican un mínimo universal por modelo; examina `foundry model info <alias>` y comprueba que el modelo se cargue en el hardware de destino.

La variante Qwen3.5-9B para CUDA se cargó en el equipo de validación, pero la inferencia falló con un error de Flash Attention de cuDNN. Una alternativa `qwen3.5-0.8b-generic-cpu:3` más pequeña, de aproximadamente 1 GB, devolvió texto, pero indicó que no se había proporcionado ninguna imagen, tanto con datos de imagen insertados como con la solicitud de URL de imagen de la extensión. Ninguna de las dos opciones de visión superó la prueba en el entorno de ejecución de Foundry Local instalado. Usa una implementación en la nube verificada y compatible con imágenes para el tutorial de visión hasta que valides la comprensión de imágenes local en tu entorno de ejecución de destino. Una carga correcta del modelo o una respuesta HTTP 200 no demuestran que el modelo comprenda imágenes.

## Ejecutar los notebooks de Python

Desde la raíz del repositorio, crea un entorno virtual de Python 3.12 o posterior y, después, instala las dependencias de inferencia con versiones fijadas:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

En macOS o Linux, actívalo con `source .venv/bin/activate`. Establece las variables del proveedor antes de iniciar el servidor de notebooks. Abre el notebook desde esta copia del repositorio y selecciona el kernel de este entorno. Cada notebook migrado localiza [foundry_client.py](../../../code/foundry_client.py) a partir de su directorio de trabajo actual, que debe estar dentro de la copia del repositorio. Ejecuta las celdas en orden. Cuando es necesario, la celda de configuración del notebook instala paquetes adicionales con versiones fijadas.

Revisa el código generado antes de ejecutarlo, especialmente la celda `exec` de la demostración de visión. No se ejecuta en un entorno aislado.

Para ejecutar las comprobaciones de regresión sin conexión de la factoría y RAG desde la raíz del repositorio:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Estas comprobaciones usan simulaciones para la inferencia en la nube y la búsqueda. No sustituyen una prueba guiada con una implementación o un índice reales.

## Codespaces e integración continua

El contenedor de desarrollo del repositorio proporciona Python, pero no todas las herramientas de desarrollo de extensiones. Para el ejemplo de TypeScript, instala primero Node.js 22 LTS y la CLI de Azure en el entorno de desarrollo. Inicia sesión con `az login` dentro de Codespaces y configura las mismas variables no secretas del punto de conexión y la implementación. La inferencia en la nube genera cargos de Azure; Codespaces no proporciona inferencia de modelos gratuita.

Foundry Local se ejecuta en el equipo que aloja la extensión o el kernel del notebook, no en el equipo donde se ejecuta el navegador. No apuntes `localhost` de un Codespace a un modelo que se ejecute en tu portátil. Usa un sistema operativo local compatible para la ejecución en el dispositivo.

Ningún flujo de trabajo de los ejemplos requiere un secreto del modelo. Para las pruebas desatendidas en la nube, usa una identidad de carga de trabajo federada con la configuración adecuada de RBAC y del entorno; no introduzcas un token de acceso personal. Mantén las pruebas sin conexión separadas de las pruebas reales facturables que se ejecutan de forma opcional.

## Referencias oficiales de la API

| Elemento | Referencia consultada |
|---|---|
| Migración del SDK de OpenAI y paquetes de Python y JavaScript | [Guía de migración](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Punto de conexión, control de versiones, ámbito del token y RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nombres de implementación de Phi y consumo mediante resource-v1 | [Implementar modelos con la CLI de Azure o Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Ciclo de vida actual de las ofertas en la nube | [Calendario de retirada de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` y cliente de JavaScript | [Lenguajes compatibles](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalación de `foundry`, carga de modelos, identificadores y API local | [Referencia de la CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Factoría del cliente de Python y comprobaciones específicas | [Implementación](../../../code/foundry_client.py), [pruebas](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**: Esta traducción se preparó con ayuda de la IA. Si hay diferencias, prevalece el original en inglés.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->