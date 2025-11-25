#!/usr/bin/env python3

"""
XY Oscilloscope Live Renderer (versione SVG)
-------------------------------------------
Carica un file SVG vettoriale (es. generato con potrace) e ne ricava
una traiettoria continua X(t), Y(t) da inviare a una scheda audio stereo.

Dipendenze:
  pip install numpy sounddevice svgpathtools

Uso:
  python3 osc_xy_svg.py sonic.svg

Nota:
  Collegare uscita stereo a oscilloscopio (L=X, R=Y) in modalità XY.
"""

import sys
import numpy as np
import sounddevice as sd
from svgpathtools import svg2paths

if len(sys.argv) < 2:
    print("Uso: python3 osc_xy_svg.py file.svg")
    sys.exit(1)

svg_path = sys.argv[1]
samplerate = 48000
gain = 0.9
samples_per_segment = 800  # Aumenta per curve più morbide

# --- Parametri temporali ---
# Durata desiderata dell'intero frame (in secondi)
frame_time =  0.01  # 10ms

# --- Carica percorsi dallo SVG ---
paths, attrs = svg2paths(svg_path)
xy_points = []

# Estrai punti da tutte le curve
for path in paths:
    for segment in path:
        # t da 0 a 1 per campionamento uniforme
        ts = np.linspace(0, 1, samples_per_segment)
        for t in ts:
            p = segment.point(t)  # numero complesso
            xy_points.append([p.real, p.imag])

xy_points = np.array(xy_points)

# Normalizza a -1..1
min_x, max_x = xy_points[:,0].min(), xy_points[:,0].max()
min_y, max_y = xy_points[:,1].min(), xy_points[:,1].max()

xy_points[:,0] = 2*(xy_points[:,0]-min_x)/(max_x-min_x) - 1
xy_points[:,1] = 2*(xy_points[:,1]-min_y)/(max_y-min_y) - 1

# --- Riscalamento temporale per ottenere frame_time ---
# Durata originale
duration_orig = len(xy_points) / samplerate

# Numero di campioni necessari per 10ms
new_length = int(samplerate * frame_time)

# Risampling lineare
indexes = np.linspace(0, len(xy_points)-1, new_length)
xy_points = xy_points[indexes.astype(int)]

# Applica gain
L = (xy_points[:,0] * gain).astype(np.float32)
R = (xy_points[:,1] * gain).astype(np.float32)
stereo = np.vstack([L, R]).T

print("Rendering XY continuo dallo SVG... CTRL+C per uscire.")

# --- Audio loop ---
def callback(outdata, frames, time, status):
    idx = callback.idx
    chunk = stereo[idx:idx+frames]

    if chunk.shape[0] < frames:
        pad = frames - chunk.shape[0]
        chunk = np.vstack([chunk, stereo[:pad]])
        callback.idx = pad
    else:
        callback.idx += frames

    outdata[:] = chunk

callback.idx = 0

with sd.OutputStream(channels=2, samplerate=samplerate, callback=callback):
    try:
        while True:
            sd.sleep(1000)
    except KeyboardInterrupt:
        print("Terminato.")

