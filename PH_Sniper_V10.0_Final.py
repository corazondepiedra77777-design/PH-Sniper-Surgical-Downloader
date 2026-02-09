import os
import subprocess
import time
import re
from playwright.sync_api import sync_playwright

def descargador_por_id_v4():
    archivo_links = "lista.txt"
    carpeta_destino = "descargas_ph"
    proxy_server = "http://192.168.43.1:8080"
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36"
    
    if not os.path.exists(carpeta_destino): os.makedirs(carpeta_destino)
    with open(archivo_links, "r") as f:
        links = [line.strip() for line in f if line.strip()]

    with sync_playwright() as p:
        print(f"🚀 MODO ID-UNIQUE (V4) - Usando Viewkeys como identificador")
        browser = p.chromium.launch(headless=False, proxy={"server": proxy_server})
        context = browser.new_context(user_agent=user_agent)
        page = context.new_page()

        for i, url in enumerate(links, 1):
            # Extraer el ID (viewkey) usando una expresión regular
            match = re.search(r"viewkey=([a-zA-Z0-9]+)", url)
            viewkey = match.group(1) if match else f"no_id_{i}"
            
            # --- VERIFICACIÓN PREVIA (Sin abrir la página aún) ---
            ya_existe = False
            for archivo in os.listdir(carpeta_destino):
                if viewkey in archivo and archivo.endswith(".mp4"):
                    if os.path.getsize(os.path.join(carpeta_destino, archivo)) > 1024 * 1024:
                        ya_existe = True
                        break
            
            if ya_existe:
                print(f"⏩ [{i}/{len(links)}] Saltando ID: {viewkey} (Ya está en el disco)")
                continue

            # --- SI NO EXISTE, PROCEDEMOS ---
            completado = False
            print(f"\n📡 [{i}/{len(links)}] Procesando ID: {viewkey}")

            while not completado:
                hls_url = None
                def interceptar(request):
                    nonlocal hls_url
                    if ".m3u8" in request.url and "phncdn.com" in request.url:
                        hls_url = request.url
                page.on("request", interceptar)

                try:
                    # Cargamos la página
                    page.goto(url, wait_until="commit", timeout=90000)
                    
                    print(f"⏳ Esperando flujo para {viewkey}... (Dale PLAY/Refresh si es necesario)")
                    
                    # Espera infinita hasta que pesques el link manualmente
                    while not hls_url:
                        time.sleep(2)
                        try: _ = page.title() # Test de conexión
                        except: print("🔄 Re-conectando con el navegador..."); time.sleep(4)

                    # Obtenemos título para el nombre, si falla usamos solo el ID
                    try:
                        titulo_raw = page.title().split(" - Pornhub")[0]
                        nombre_limpio = "".join([c for c in titulo_raw if c.isalnum() or c in " _-"]).strip()
                    except:
                        nombre_limpio = "video"

                    nombre_final = f"{nombre_limpio}_{viewkey}.mp4"
                    ruta_final = os.path.join(carpeta_destino, nombre_final)

                    print(f"🎯 Capturado: {nombre_final}")
                    print(f"📥 Descargando a 6 hilos...")

                    comando = [
                        'yt-dlp',
                        '--proxy', proxy_server,
                        '--user-agent', user_agent,
                        '--referer', "https://es.pornhub.com/",
                        '--no-check-certificate',
                        '--concurrent-fragments', '6',
                        '-o', ruta_final,
                        hls_url
                    ]
                    
                    resultado = subprocess.run(comando)

                    if os.path.exists(ruta_final) and os.path.getsize(ruta_final) > 1024 * 1024:
                        print(f"✅ ¡LOGRADO! ID {viewkey} guardado.")
                        completado = True
                    else:
                        print("❌ Error en descarga. Reintentando...")
                        if os.path.exists(ruta_final): os.remove(ruta_final)
                        hls_url = None

                except Exception as e:
                    print(f"⚠️ Error de red/navegador: {e}")
                    time.sleep(5)

        browser.close()

if __name__ == "__main__":
    descargador_por_id_v4()

