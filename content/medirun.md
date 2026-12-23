---
order: 5
title: "MediRun"
summary: "A small hospital delivery car that follows a line and finds the right door with an on-board camera."
year: 2026
tags: [ESP32, FreeRTOS, PID control, TinyML, Edge Impulse, C++]
role: "Team member"
team: "team of 2"
repo: https://github.com/saleh-khaled-eng/medirun
video: https://youtu.be/HagTkJxsstw
card: "Small robot car that delivers items inside a hospital"
caption_cover: "3D illustration of the delivery car"
caption_clip: "The car follows the line, stops at the door marked with a circle and turns green"
caption_1: "The real car following its line"
caption_2: "FreeRTOS tasks across the two ESP32 cores"
caption_3: "On-board model recognising a door sign"
---

## Problem

Nurses spend part of every shift walking to fetch and return small items such as medicines and samples.

## What we built

MediRun carries a box along a marked corridor and stops by itself at the requested room. The nurse picks a destination on an infrared remote or on a web page served by the car. No cloud is needed while it runs.

## How it works

- **Driving:** three infrared sensors read a black line, and a PID controller steers 100 times per second.
- **Finding the door:** at each door the car turns its camera right and left. A small neural network (MobileNetV2, trained in Edge Impulse) recognises the sign: circle, square or triangle.
- **Software:** seven FreeRTOS tasks share the two ESP32 cores, so steering stays on time while the model and the web page run.
- **Safety:** the car stops for obstacles closer than 20 cm and never moves before the start button.

## Results

- 97.2 % validation and 93.0 % test accuracy on a set of 223 images.
- About 1.5 seconds per picture on the ESP32, using 160 KB of RAM.
- All 10 functional tests passed in a real corridor.

The known limits are the 180 degree turn, which sometimes slips on smooth tiles, and the slow inference, which a newer ESP32-S3 should improve. The car is based on the Freenove 4WD kit.
