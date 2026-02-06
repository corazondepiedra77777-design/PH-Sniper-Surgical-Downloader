![PH Sniper Banner](banner.png)
PH Sniper V9.8 (Final Release) 🛡️
[English version below]

🇪🇸 Descripción (Español)
Script quirúrgico de alto rendimiento diseñado para la descarga de videos y Shorties. A diferencia de IDM o XDM, este script utiliza un "radar" selectivo para ignorar el tráfico basura de pre-carga y capturar únicamente el flujo de video deseado.

Características principales:

Sniper Mode: Filtra automáticamente los más de 40 enlaces basura que aparecen en Shorties.

Vertical Fix: Optimizado para resoluciones 9:16 (Shorts/Reels), forzando el ancho a 720p para ahorrar espacio.

Anti-404: Inyecta cabeceras Referer dinámicas para evitar errores de fragmentos no encontrados.

Modo Balanceado: Prioriza 720p pero permite 1080p si el servidor no ofrece otra opción, evitando bucles de error.

🇺🇸 Description (English)
High-performance surgical script designed for downloading videos and Shorties. Unlike IDM or XDM, this script uses a selective "radar" to ignore pre-fetch junk traffic and capture only the intended video stream.

Key Features:

Sniper Mode: Automatically filters the 40+ junk links that appear in Shorties.

Vertical Fix: Optimized for 9:16 resolutions (Shorts/Reels), forcing width to 720p to save disk space.

Anti-404: Injects dynamic Referer headers to prevent "fragment not found" errors.

Balanced Mode: Prioritizes 720p but allows 1080p if the server offers no other option, preventing error loops.

🛠️ Requisitos / Requirements
Python 3.x

pip install playwright yt-dlp

playwright install chromium

💡 Uso / Usage
Coloca los links en lista.txt. / Place your links in lista.txt.

Ejecuta / Run: python PH_Sniper_V9.8_Final.py

Tip: No hagas scroll mientras el script busca la señal. / Do not scroll while the script is searching for the signal.


---


🔧 Instalación Manual de Chrome (Playwright Fix) / Manual Chrome Installation (Playwright Fix)
[English version below]

🇪🇸 Pasos para configuración manual (Versión 145): Si el comando playwright install falla, sigue estos pasos:

Descargar: Baja el binario de Chrome 145 desde el enlace de abajo.
https://storage.googleapis.com/chrome-for-testing-public/145.0.7632.6/win64/chrome-win64.zip

Ubicación: Ve a la carpeta de Playwright en Windows: %USERPROFILE%\AppData\Local\ms-playwright

Configuración: * Crea una carpeta llamada chromium-1045 (o la que indique tu error de consola).

Extrae el contenido del ZIP dentro.

El ejecutable debe estar en: ...\chromium-1045\chrome-win\chrome.exe.

Verificación: Ejecuta el script; Playwright detectará la carpeta automáticamente.

🇺🇸 Steps for manual configuration (Version 145): If the playwright install command fails, follow these steps:

Download: Get the Chrome 145 binary from the link above.

Location: Go to the Playwright folder on Windows: %USERPROFILE%\AppData\Local\ms-playwright

Setup: * Create a folder named chromium-1045 (or whichever your console error specifies).

Extract the ZIP content inside.

The executable must be located at: ...\chromium-1045\chrome-win\chrome.exe.

Verification: Run the script; Playwright will detect the folder automatically.

---

### 👤 Créditos / Credits
Este proyecto fue desarrollado y pulido gracias a la colaboración y asistencia técnica de **Gemini (Google AI)**, quien ayudó en la arquitectura del Sniper Mode y la resolución de conflictos de red.

This project was developed and refined with the technical assistance of **Gemini (Google AI)**, who helped in the Sniper Mode architecture and network conflict resolution.

---

### 📦 Descarga Manual de Binarios (Opcional) / Manual Binary Download
Si tienes problemas con la instalación automática de Playwright, aquí tienes el enlace al binario de Chrome compatible (Versión 145 - Aprox. 172MB comprimido / 500MB descompuesto):

If you have issues with Playwright's automatic installation, here is the link to the compatible Chrome binary (Version 145 - Approx. 172MB zipped / 500MB unzipped):

🔗 [Descargar Chrome 145 / Download Chrome 145](https://storage.googleapis.com/chrome-for-testing-public/145.0.7632.6/win64/chrome-win64.zip)

---