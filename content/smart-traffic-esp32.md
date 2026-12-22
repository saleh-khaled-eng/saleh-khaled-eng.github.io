---
order: 5
hidden: true
title: "Smart Traffic Intersection"
summary: "A traffic light controller that gives emergency vehicles priority, built with FreeRTOS on an ESP32-S3."
year: 2026
tags: [ESP32-S3, FreeRTOS, C++, PlatformIO, Embedded systems]
role: "Sole developer"
team: "solo"
repo: https://github.com/saleh-khaled-eng/smart-traffic-esp32
---

## Problem

An intersection has to share green time fairly between two roads and still react at once when an emergency vehicle arrives.

## What I built

A working model of a two-road intersection on a breadboard, with two traffic lights, an infrared remote that plays the emergency vehicle, a buzzer as the siren and a potentiometer that sets the green times.

## How it works

- In normal mode the roads take turns: green, 3 seconds of orange, then red. The two green times always add up to 30 seconds, and the knob gives road A between 10 and 20 of them.
- When a remote key is pressed, the other road goes orange then red, and the emergency road gets 30 seconds of green while the siren plays.
- Six FreeRTOS tasks do the work. The controller waits on a semaphore with a timeout equal to the time left in the phase, so one call handles both normal timing and emergencies without polling. A mutex protects the shared state.

## Results

The full cycle and emergencies from both roads worked on the real circuit.

The most useful lesson was a hardware one: the infrared receiver stayed silent on GPIO 19 because that pin is also a USB data line on the ESP32-S3. Moving it to GPIO 4 solved it.
