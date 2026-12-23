---
order: 7
title: "Satellite Fault Detection"
summary: "An LSTM model that finds faults in real NASA satellite telemetry, built at the Spacethon 2026 hackathon."
year: 2026
tags: [Python, LSTM, Keras, Anomaly detection, Time series]
role: "Team member"
team: "hackathon team"
repo: none
card: "AI model that spots faults in NASA satellite data"
caption_cover: "Fault found in real NASA satellite data"
caption_1: "Model error jumps when the fault starts"
caption_2: "Precision of each model we tried"
---

## Problem

Satellites send thousands of readings, and a missed fault can end a mission. Watching them by hand is slow and tiring.

## What we built

During the two-day Spacethon 2026 hackathon at KFUPM, our team built a detector that learns what normal telemetry looks like and raises an alarm when the signal stops matching it. We used real public data from the NASA SMAP satellite, channel P-2, a power channel.

## How it works

- An LSTM autoencoder trains only on 2,880 minutes of normal operation, in windows of 50 minutes.
- On new data it tries to rebuild the signal. A large rebuilding error means something unusual.
- A filter raises the alarm only when the error stays high for 10 minutes or more, which removes short spikes.

## Results

- Precision 88.9 % and recall 84.2 % on 8,179 minutes of test data.
- 1,031 fault minutes flagged correctly and 129 false ones.
- The filter reduced false alarms from 285 to 129.

We reached this after five attempts. The first model, an Isolation Forest, had a precision of only 4.2 %, because it looked at each point alone and ignored time. The final numbers come from one channel with one fault, so they do not show how the model would perform on other channels.
