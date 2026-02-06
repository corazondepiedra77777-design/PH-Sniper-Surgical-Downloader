import os
import subprocess
import time
import re
from playwright.sync_api import sync_playwright

def universal_sniper_v9_8_final():
    archivo_links = "lista.txt"
    carpeta_destino = "descargas_universales"
    proxy_server = "http://192.168.43.1:8080"
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36"
    
    if not os.path.exists(carpeta_destino): os.makedirs(carpeta_destino)
    with open(archivo_links, "r") as f:
        links = [line.strip() for line in f if line.strip()]

    with sync_playwright() as p:
        print(f"🔥 V9.8 - SNIPER FORCE (Resuelve Error de Formato)")
        browser = p.chromium.launch(headless=False, proxy={"server": proxy_server})
        context = browser.new_context(user_agent=user_agent)
        page = context.new_page()

        for i, url in enumerate(links, 1):
            match = re.search(r"viewkey=([a-zA-Z0-9]+)", url)
            v_id = match.group(1) if match else url.strip('/').split('/')[-1].split('?')[0]

            if any(v_id in f for f in os.listdir(carpeta_destino)):
                print(f"⏩ [{i}/{len(links)}] Saltando {v_id}")
                continue

            completado = False
            while not completado:
                hls_url = None
                
                def interceptar(request):
                    nonlocal hls_url
                    u = request.url.lower()
                    # Bloqueo estricto de los 40 streams basura
                    basura = ["etahub", ".ts", "preview", "p_h_t_v", "segment", "track", "pixel", "ads", "cover"]
                    
                    if any(ext in u for ext in [".m3u8", ".mpd", "videoplayback"]):
                        if not any(b in u for b in basura):
                            if hls_url is None: hls_url = request.url

                page.on("request", interceptar)

                try:
                    page.goto(url, wait_until="commit", timeout=90000)
                    print(f"⏳ Sniper en {v_id}... Analizando flujo disponible...")

                    while not hls_url:
                        time.sleep(2)
                        try: _ = page.title()
                        except: break

                    referer = url
                    if "pornhub" in url: referer = "https://es.pornhub.com/"
                    
                    try:
                        titulo_raw = page.title().split(" - ")[0]
                        nombre_limpio = "".join([c for c in titulo_raw if c.isalnum() or c in " _-"])[:40].strip()
                    except: nombre_limpio = "video"

                    ruta_final = os.path.join(carpeta_destino, f"{nombre_limpio}_{v_id}.mp4")
                    print(f"🎯 Capturado: {v_id}")

                    # --- CAMBIO MAESTRO PARA EVITAR EL ERROR ---
                    # Intentamos 720p, si no existe, bajamos lo que haya disponible (best)
                    # Esto evita el mensaje 'Requested format is not available'
                    comando = [
                        'yt-dlp',
                        '--proxy', proxy_server,
                        '--user-agent', user_agent,
                        '--referer', referer,
                        '-f', 'bestvideo[width<=720]+bestaudio/best[width<=720] / best[width<=720] / best', 
                        '--no-check-certificate',
                        '--no-playlist',
                        '--concurrent-fragments', '6',
                        '-o', ruta_final,
                        hls_url
                    ]
                    
                    resultado = subprocess.run(comando)

                    if resultado.returncode == 0 and os.path.exists(ruta_final):
                        print(f"✅ ¡LOGRADO!")
                        completado = True
                    else:
                        print("❌ Error de formato o descarga. Reintentando con flujo alterno...")
                        if os.path.exists(ruta_final): os.remove(ruta_final)
                        hls_url = None
                        page.reload() 
                        time.sleep(5)

                except Exception as e:
                    print(f"⚠️ Error: {e}")
                    time.sleep(5)

        browser.close()

if __name__ == "__main__":
    universal_sniper_v9_8_final()