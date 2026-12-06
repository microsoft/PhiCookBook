# Asistente de programación Phi para Visual Studio Code

Crea un participante de Copilot Chat que genere código a partir de texto o de la imagen de un gráfico. Microsoft Foundry Models es el proveedor predeterminado; Microsoft Foundry Local es el proveedor opcional en el dispositivo.

Este ejemplo usaba anteriormente GitHub Models, que se retiró en julio de 2026.

## Requisitos previos

Instala Node.js 22 LTS, npm y Visual Studio Code 1.102 o posterior con acceso a GitHub Copilot Chat. Los SDK con versiones fijadas requieren Node.js 22, también en el host de extensiones. El comando `/help` usa un modelo de Copilot; los comandos `/gen` y `/image` usan el proveedor de Foundry seleccionado.

Para la inferencia en la nube, necesitas una suscripción de Azure, un recurso y un proyecto de Foundry, implementaciones compatibles de modelos de texto y visión, Azure CLI y acceso **Cognitive Services OpenAI User** al recurso. Sigue la [configuración compartida de Foundry](../../../../README-foundry.md) para obtener instrucciones sobre implementación, RBAC, autenticación con Entra ID, asignaciones de modelos, instalación local, hardware y Codespaces.

## Configurar y ejecutar

1. En una terminal, abre esta carpeta desde tu copia del repositorio:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edita `.env` con el punto de conexión del recurso y los nombres de las implementaciones. Conserva `MODEL_PROVIDER=foundry` y `FOUNDRY_AUTH=entra`. Inicia sesión con `az login` en este entorno. El depurador lee `.env`; las claves no se almacenan en la configuración de VS Code. El punto de conexión v1 no requiere configurar una versión de API con fecha.
3. Abre esta carpeta en VS Code. Ejecuta `npm run compile` y, después, presiona **F5** para iniciar Extension Development Host.
4. En la nueva ventana, abre Copilot Chat y prueba `@phicoding /help`, `@phicoding /gen Write a Python sorting function` y `@phicoding /image https://YOUR-HOST/chart.png`. Usa una URL accesible de PNG o JPG que contenga datos de ejemplo no confidenciales.

Solo si se requiere autenticación mediante clave, establece explícitamente `FOUNDRY_AUTH=api-key` y `FOUNDRY_API_KEY` en tu archivo `.env` excluido del control de versiones. Nunca confirmes el archivo en el repositorio.

## Usar Foundry Local

Instala la CLI y consulta el catálogo como se describe en la [configuración local](../../../../README-foundry.md#set-up-local-inference). Ejecuta `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` y `foundry model list --loaded --verbose`. Actualiza `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Sustituye `PORT` y el identificador del modelo por los valores que devuelve la CLI y, después, reinicia Extension Development Host. Phi-4-mini solo admite texto. Para `/image`, carga un modelo cuya salida de `foundry model info` confirme la compatibilidad con visión, por ejemplo `qwen3.5-9b` si está disponible, y establece `FOUNDRY_LOCAL_VISION_MODEL` con su identificador completo una vez cargado. Sin este valor, el comando informa de que falta configuración en lugar de enviar imágenes a un modelo de texto o a la nube.

## Comprobar el ejemplo

```powershell
npm run test:unit
npm run lint
npm run package
```

Las pruebas unitarias comprueban la factoría y los tres controladores de comandos con un punto de conexión HTTP local simulado y una API de VS Code simulada. No demuestran que se haya realizado una inferencia real ni que exista una sesión real de Copilot. Ejecuta manualmente los tres comandos anteriores con tus implementaciones y modelos locales para comprobar el resultado generado. `/gen` y `/image` devuelven código; no ejecutan las funciones generadas.

[CAPTURA DE PANTALLA NECESARIA: configuración de Foundry autenticada con Entra y salida de /gen.]

[CAPTURA DE PANTALLA NECESARIA: configuración del modelo de visión de Foundry Local y salida de /image.]

## Implementación y referencias

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) conserva los comandos y los prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centraliza la selección del proveedor, las credenciales y los nombres de los modelos. Se ha eliminado la configuración anterior de tokens.

Consulta la [guía de migración del SDK de OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), la [referencia de autenticación v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), la [referencia de la CLI de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) y la [API de chat de VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**: Esta traducción se preparó con ayuda de la IA. Si hay diferencias, prevalece el original en inglés.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->