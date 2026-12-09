# Crear un agente de Copilot Chat para Visual Studio Code con Phi y Microsoft Foundry

Amplía Copilot Chat con `@phicoding`, un participante que genera código a partir de un prompt en lenguaje natural o de la imagen de un gráfico. Usa Microsoft Foundry Models para la inferencia en la nube o Microsoft Foundry Local para la inferencia en el dispositivo.

Este ejemplo usaba anteriormente GitHub Models, que se retiró en julio de 2026.

## Explorar los comandos

| Comando | Comportamiento |
|---|---|
| `@phicoding /help` | Presenta el asistente mediante la API de modelos de lenguaje de VS Code Copilot. Requiere acceso a Copilot. |
| `@phicoding /gen <prompt>` | Genera código con el modelo de texto configurado. |
| `@phicoding /image <url>` | Genera código para recrear un gráfico con un modelo compatible con visión y una URL de PNG o JPG. |

El registro del participante, los prompts y los parámetros de generación permanecen en [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Estos comandos devuelven texto generado, no llamadas ejecutables a herramientas. Revisa el código generado antes de ejecutarlo.

## Configurar los modelos

Sigue la [configuración de Foundry y las asignaciones de modelos](../../../../code/README-foundry.md). Los requisitos previos para la nube son una suscripción de Azure, un recurso y un proyecto de Foundry, implementaciones compatibles de modelos de texto e imagen y acceso **Cognitive Services OpenAI User** al recurso para el punto de conexión OpenAI v1. Inicia sesión con `az login`. Entra ID es la opción predeterminada; una clave de API es una alternativa explícita.

El modelo anterior `Phi-3.5-mini-instruct` se asigna a una implementación de texto como `Phi-4-mini-instruct`. El anterior `Phi-3.5-vision-instruct` se asigna a una implementación compatible con imágenes como `Phi-4-multimodal-instruct`. Comprueba la disponibilidad regional y la compatibilidad con el punto de conexión v1 de la implementación que elijas; el valor configurado es el nombre de tu implementación, no un identificador de modelo con el prefijo del proveedor.

Para el uso local, instala Foundry Local y consulta su catálogo. Empieza con `foundry model load phi-4-mini` para texto. Para imágenes, selecciona un modelo que indique explícitamente que admite visión, como `qwen3.5-9b` si está disponible. Los requisitos de hardware y descarga se describen en la configuración compartida; no sustituyas `/image` por un modelo que solo admita texto.

## Ejecutar la extensión

1. Clona este repositorio y abre [la carpeta de la extensión](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) en Visual Studio Code.
2. Instala Node.js 22 LTS y npm. En la carpeta de la extensión, ejecuta `npm ci`.
3. Copia `.env.sample` en `.env`. Establece `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` y `FOUNDRY_VISION_DEPLOYMENT`, o selecciona `MODEL_PROVIDER=foundry-local` y configura el punto de conexión local y los identificadores completos de los modelos cargados.
4. Ejecuta `npm run compile` y, después, presiona **F5**. En el host de desarrollo de extensiones, abre Copilot Chat y prueba los tres comandos anteriores.

El [README del ejemplo](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) contiene los pasos completos de configuración y validación. El depurador lee `.env`, que está excluido del control de versiones; los secretos ya no deben estar en la configuración de VS Code.

## Comprender el cliente

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) es la única factoría de proveedores. Usa el SDK de OpenAI y `DefaultAzureCredential` con un proveedor de tokens que los actualiza para la inferencia en la nube. La inferencia local usa un punto de conexión de bucle local compatible con OpenAI y no usa credenciales de la nube. La factoría rechaza la configuración incompleta y nunca cambia de proveedor de forma silenciosa.

El punto de conexión v1 de la nube termina en `/openai/v1/`; no se necesita un parámetro `api-version` con fecha. Consulta la [guía oficial de migración](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) y la [referencia de autenticación v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Prueba las demostraciones relacionadas de Python:

- [Generar código a partir de un prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generar código a partir de la imagen de un gráfico](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Capturas de pantalla y referencias

Las capturas de pantalla del proveedor anterior ya no reflejan la configuración y no se muestran aquí.

[CAPTURA DE PANTALLA NECESARIA: punto de conexión de la implementación de Foundry y configuración de la extensión autenticada con Entra.]

[CAPTURA DE PANTALLA NECESARIA: @phicoding /help y /gen en el host de desarrollo de extensiones.]

[CAPTURA DE PANTALLA NECESARIA: @phicoding /image con un modelo de Foundry Local compatible con visión.]

- [Referencia de la CLI de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Crear una extensión de VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API de chat de VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->