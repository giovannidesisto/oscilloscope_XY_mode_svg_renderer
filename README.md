# XY Oscilloscope Live Renderer (SVG Version)

This Python project allows you to render vector SVG images as continuous XY trajectories, 
outputting them through your stereo audio channels. You can connect the output to an oscilloscope in XY mode to visualize your SVG artwork in real-time.


![Simple output](image.png)
---

## Table of Contents

1. [Features](#features)
2. [Dependencies](#dependencies)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Preparing SVG Files](#preparing-svg-files)
6. [Configuration](#configuration)
7. [Example](#example)
8. [Troubleshooting](#troubleshooting)
9. [License](#license)

---

## Features

- Converts SVG vector paths into XY audio signals.
- Outputs continuous waveforms via stereo audio channels (Left = X, Right = Y).
- Simple Python implementation using `numpy`, `sounddevice`, and `svgpathtools`.
- Supports any SVG file with continuous paths.
- Adjustable rendering parameters for smoothness and gain.

---

## Dependencies

The project requires Python 3 and the following packages:

```bash
pip install numpy sounddevice svgpathtools
```



## Installation

Clone the repository:

``` bash
git clone https://github.com/yourusername/xy-oscilloscope-renderer.git
cd xy-oscilloscope-renderer
```
## Usage
Run the script with your SVG file:

```bash
python3 osc_xy_svg.py your_image.svg
```

## Preparing SVG Files

If your image is in PNG format, convert it to SVG on Linux using Potrace or Inkscape:

Using Potrace:
1 Convert PNG to monochrome PBM:
```bash
mkbitmap input.png -o output.pbm
```
2 Convert PBM to SVG:
```bash
potrace output.pbm -s -o output.svg
```

Using Inkscape:
```bash
inkscape input.png --export-plain-svg=output.svg
```

## Configuration

The script contains some adjustable parameters:

samplerate – Audio sample rate (default 48000 Hz)

gain – Output amplitude scale (-1 to 1)

samples_per_segment – Number of points sampled per SVG segment; higher values = smoother curves

frame_time – Duration per frame in seconds (default 0.01 s)

Modify these variables at the top of the script to optimize your waveform rendering.

## Example
```bash
python3 osc_xy_svg.py sonic.svg
```

This will render the sonic.svg file as audio waveforms continuously. Connect to an XY oscilloscope to visualize.


## Troubleshooting

No sound or choppy output: Ensure your audio output supports stereo and the correct sample rate.

SVG not rendering correctly: Make sure the SVG contains paths, not just raster images. Use potrace or Inkscape to convert PNGs properly.

KeyboardInterrupt not working: Run the script in a standard terminal; some IDE consoles may not propagate CTRL+C correctly.



## License

This project is released under the MIT License.









