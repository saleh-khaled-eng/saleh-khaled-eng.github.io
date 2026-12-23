---
order: 1
title: "SkyCheck"
summary: "A pre-flight check that measures the health of each drone motor and blocks arming when one is faulty."
year: 2026
tags: [ESP32-S3, MQTT over TLS, Python, Flask, Mosquitto, MAVLink, scikit-learn, ThingsBoard]
role: "Team member"
team: "team of 4"
repo: https://github.com/saleh-khaled-eng/SkyCheck/tree/final-implementation
card: "Checks drone motors before every flight"
caption_cover: "The test drone with the SkyCheck box on top"
caption_clip: "A motor spinning on the drone, then the box with its red status light on"
caption_1: "Motor close-up, with the SkyCheck box behind"
caption_2: "The final drone from the other side, microphone on top"
caption_3: "Dashboard after a passed check: READY to fly"
---

## Problem

Pilots usually check drone motors by eye before a flight. Small faults are easy to miss, and nothing is recorded.

## What we built

SkyCheck spins one motor at a time for 7 seconds with the propellers off, measures the vibration, and gives one answer: READY, CAUTION or NOT READY. After NOT READY it stops the flight controller from arming.

## How it works

- **On the drone:** an ESP32-S3 reads four vibration sensors at 500 Hz, plus a microphone and a temperature sensor. It sends only the computed features, about 3 KB per check instead of 192 KB of raw data.
- **On the laptop:** a Python application receives the data over encrypted MQTT, compares each motor with its own healthy baseline and shows the result on a live dashboard.
- **In the cloud:** ThingsBoard keeps the history of every check.

## Results

- 0 false alarms in 40 healthy motor results.
- Every tape fault was detected, including a very small one that only the neighbouring sensors could see.
- It found a real fault nobody planned: a wire pressing on a motor.
- The decision takes 55 to 69 ms, and the median MQTT round trip is 8.1 ms.
- Arming was blocked on the real Pixhawk until a new check passed.

The simple baseline ratio worked as well as the machine learning score, so it makes the decision. All tests were on one drone, at 15 % throttle, without propellers.
