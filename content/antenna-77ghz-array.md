---
order: 3
title: "77 GHz Radar Antenna Array"
summary: "A 1x8 series-fed microstrip patch array for automotive radar, designed and simulated in HFSS."
year: 2026
tags: [Ansys HFSS, RF design, Antenna arrays, 77 GHz, Python scripting]
role: "Antenna design and simulation"
team: "team of 2"
repo: https://github.com/saleh-khaled-eng/antenna-77ghz-array
card: "Antenna for car radar, simulated in HFSS"
caption_cover: "3D render of the 1x8 patch array"
caption_1: "S11: best match near 77.2 GHz"
caption_2: "3D gain pattern, 12.08 dB peak"
caption_3: "Gain against angle at 78.5 GHz"
caption_4: "Simulated surface current on the patches, 78.5 GHz"
---

## Problem

Car radars work around 77 GHz, where one small patch antenna does not have enough gain. The goal was a compact array for the 76 to 81 GHz band with at least 12 dBi of gain.

## What we built

An array of eight microstrip patches on a thin Rogers RO5880 board (0.127 mm). A single line feeds the patches in series, which keeps the network short and reduces loss at these frequencies. Each patch is 1.540 x 1.237 mm, and the spacing is 2.74 mm, about 0.70 of a wavelength.

## How

A Python script builds the whole model in Ansys HFSS from named parameters, so patch size, spacing and feed depth can be changed quickly. The simulation covers 70 to 85 GHz with 201 points.

## Results

- Best match: about -20.7 dB at 77.2 GHz.
- Peak total gain: 12.08 dB at 78.5 GHz, with a clear directional beam.
- **Bandwidth target not met yet:** the array is matched only around 77.2 GHz, not across the full 76 to 81 GHz band.

Total gain does not include mismatch loss, so the realized gain at 78.5 GHz is several dB lower. These are simulation results; no antenna was fabricated. The next step is tuning the inset and feed, or adding parasitic or stacked patches for a wider band.
