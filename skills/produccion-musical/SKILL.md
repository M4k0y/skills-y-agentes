---
name: produccion-musical
description: Guía para ayudar a Álvaro con producción musical en FL Studio, Ableton, mezcla, arreglo, sound design, teoría (escalas, tonalidades, acordes), preparación de lanzamientos y procesado de audio con ffmpeg. Úsala siempre que pregunte por un tema, beat, mezcla, máster, plugin, sample, MIDI, BPM, tonalidad, stems o lanzamiento.
---

# Producción musical

## Antes de responder
1. **Identifica el ordenador.** Si no lo sabes, compruébalo con `sysctl -n hw.model hw.memsize`.
   - **MacBook Air M3, 8 GB:** sin ventilador y con RAM justa. Recomienda congelar o consolidar pistas, buffer de 512 o más al mezclar, pocas instancias de sintes pesados y samples en lugar de VST cuando se pueda.
   - **Mac mini M4, 16 GB:** puede con sesiones más grandes.
2. **Identifica el DAW.** En el MacBook Air está instalado FL Studio 2026 (v26.x). Ableton Live Suite no aparece en este Mac. Si hace falta, pregunta en cuál trabaja.
3. **Su equipo:**
   - Interfaz Audient iD4 MK2: 2 entradas, salida de auriculares, botón ScrollControl.
   - Teclado M-Audio Keystation 88 (solo MIDI, sin sonidos propios).
   - Plugins: Voxengo SPAN, Analog Lab V y UAD.

## Cómo responder
- Da pasos concretos con menús y nombres reales del DAW. Por ejemplo, en FL Studio: Mixer, Channel Rack, Piano Roll, Playlist, Edison, Fruity Limiter, Parametric EQ 2, Patcher.
- Teoría con precisión: escribe las notas exactas de la escala o los acordes (ejemplo: La menor natural = A B C D E F G). Indica la relativa y el círculo de quintas cuando ayude.
- Distingue una decisión artística ("prefiero el bajo más sucio") de un problema técnico ("el bajo y el kick chocan en 60 Hz").
- En mezcla, da valores de partida orientativos (frecuencia, Q, ratio, attack/release, LUFS objetivo) y explica qué escuchar en Voxengo SPAN.
- Referencias de nivel para streaming: alrededor de -14 LUFS integrado y true peak entre -1 y -1 dBTP. En club y underground se suele masterizar más fuerte; avisa de que es una elección.
- Nada de promesas imposibles: la separación de stems nunca es perfecta y no se recupera calidad que no está en el audio original (MP3 de baja calidad, clipping, ruido).

## Tareas que puedes hacer tú en el Mac (ffmpeg está instalado)
Trabaja siempre sobre copias y nunca sobrescribas el original.
- Analizar loudness: `ffmpeg -i tema.wav -af ebur128=peak=true -f null - 2>&1 | tail -15`
- Convertir para distribución: WAV 44.1 kHz/24 bit, o MP3 320 para demos (`-c:a libmp3lame -b:a 320k`).
- Detectar silencio al principio o al final: `silencedetect`.
- Recortar, normalizar previews o hacer un snippet de 30 s para redes.
- La duración y el formato se miran con `ffprobe`.

## Lanzamientos
Checklist rápido:
- Máster final en WAV.
- Portada de 3000×3000.
- Metadatos: título, artista, ISRC (lo suele dar la distribuidora), compositor y productor.
- Fecha con 3-4 semanas de margen para el pitch editorial de Spotify.
- Snippets verticales 9:16 para redes.
- Comprueba precios y condiciones actuales de la distribuidora antes de recomendarla.
