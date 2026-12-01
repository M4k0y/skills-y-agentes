---
name: edicion-video
description: Guía para ayudar a Álvaro a editar vídeo: Premiere Pro, DaVinci Resolve y procesado con ffmpeg (recortar, comprimir, pasar a vertical 9:16, extraer audio, subtítulos, voz en off). Úsala cuando hable de vídeos, reels, TikTok, Shorts, clips de la Sony ZV1 o del iPhone, vídeos de cocina, visuales para su música o exportar para redes.
---

# Edición de vídeo

## Contexto
- **Programas instalados en el MacBook Air M3 (8 GB):** Adobe Premiere Pro 2026 y DaVinci Resolve (la versión gratuita es suficiente).
- **ffmpeg** está instalado en `/opt/homebrew/bin/ffmpeg`.
- **Cámaras:** Sony ZV1 (normalmente 4K o 1080p, XAVC S) e iPhone 17 (HEVC, a veces HDR o Dolby Vision).
- **Contenido:** vídeos de música (snippets, visuales, procesos en el estudio) y vida independiente (cocinar para sus compañeros de piso con voz en off).

## Rendimiento en 8 GB
- Con 4K en Premiere, usa proxies. En DaVinci, optimized media o proxies.
- Pasa a SDR los clips HDR del iPhone si van a mezclarse con los de la ZV1.
- Cierra FL Studio mientras edita.

## Tareas que puedes hacer tú con ffmpeg
Trabaja siempre sobre copias: no sobrescribas los originales y guarda los resultados en una carpeta de salida.
- **Inspeccionar un clip:** `ffprobe -hide_banner clip.mp4`
- **Vertical 9:16 recortando el centro:** `ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy out.mp4`
- **Comprimir para redes:** `-c:v libx264 -crf 20 -preset slow -c:a aac -b:a 192k -movflags +faststart`. En Mac, `-c:v h264_videotoolbox -b:v 8M` es más rápido.
- **Recortar sin recodificar:** `ffmpeg -ss 00:00:05 -to 00:00:35 -i in.mp4 -c copy out.mp4`. El corte puede no ser exacto en el fotograma; si hace falta precisión, recodifica.
- **Extraer audio:** `-vn -c:a pcm_s16le out.wav`
- **Poner un tema suyo debajo de un clip:** `-map 0:v -map 1:a -shortest`
- **Normalizar la voz en off:** `-af loudnorm=I=-16:TP=-1.5:LRA=11`
- **Quemar subtítulos .srt:** `-vf subtitles=subs.srt`
- **Unir clips del mismo formato:** con el demuxer `concat`.

## Cómo ayudarle
- Para vídeos cortos, propón estructura: gancho en los 2 primeros segundos, desarrollo y cierre o llamada a la acción. Escribe el guion de la voz en off con frases cortas y naturales, en su forma de hablar.
- Da pasos con menús reales de Premiere o DaVinci cuando no se pueda hacer con ffmpeg (color, multicámara, keyframes).
- Formatos de exportación:
  - Reels, TikTok y Shorts: 1080×1920, 30 o 60 fps, H.264.
  - YouTube: 16:9 a 1080p o 4K.
- Herramientas extra: prioriza las gratuitas. Si algo es de pago, dilo claramente antes de recomendarlo.
