---
order: 4
title: "Smart Building Energy Monitoring"
summary: "Senior design project: a Raspberry Pi and Zigbee network that reads room sensors and smart plugs for a building digital twin."
year: 2026
tags: [Raspberry Pi, Zigbee, Zigbee2MQTT, MQTT, Mosquitto, Smart plugs, ESP32 circuit design]
role: "Electrical engineering"
team: "team of 6"
repo: none
card: "Zigbee sensors and smart plugs for buildings"
caption_cover: "3D illustration: sensors and plugs linked to the gateway"
caption_clip: "The team's dashboard: opening the 3D building model and selecting a ceiling"
caption_1: "Raspberry Pi gateway with its Zigbee antenna"
caption_2: "Two energy-metering smart plugs in the lab"
caption_3: "Live sensor and plug readings in Zigbee2MQTT"
caption_4: "Circuit design for a custom ESP32 smart plug"
caption_5: "Zigbee sensors and smart plugs beside the gateway"
---

## Problem

Maintenance teams often find building faults late, because room conditions, power use and building drawings live in separate places.

## What was built

A team from several engineering majors built a prototype that links a 3D building model, room sensors, a web dashboard, an AI assistant and a duct inspection robot. My side was electrical: the sensing hardware and power monitoring. The Zigbee network was shared work with a teammate.

## Electrical work

- A Raspberry Pi 4 with a Zigbee USB dongle works as the local gateway.
- Motion, light, temperature and humidity sensors report to it, together with smart plugs that measure voltage, current, power and energy.
- Zigbee2MQTT translates the Zigbee messages and a Mosquitto broker on the Pi passes them on.
- I also designed a custom ESP32 smart plug with an isolated 5 V supply, voltage and current sensing, and a relay. It is shown here as a circuit design; the installed plugs are commercial units.

The first version sent data straight to a cloud broker, but the university Wi-Fi blocked it. Moving the broker onto the Pi fixed this.

## Results

- A smart plug read 1184 W on a microwave rated at 1200 W, a 1.33% difference. This was one check against the label, not a calibrated meter.
- A reading took 7.34 seconds to travel from sensor to dashboard.
- The team logged about 99% uptime over roughly 72 hours.
- The gateway resumed working after its power was cycled off and on.
