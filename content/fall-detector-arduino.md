---
order: 7
hidden: true
title: "Fall Detector"
summary: "An Arduino bedside monitor that calls for help after a fall, a loud cough or an unusual temperature."
year: 2025
tags: [Arduino, C++, MPU9250, DHT11, Sensors]
role: "Team member"
team: "small team"
repo: https://github.com/saleh-khaled-eng/fall-detector-arduino
---

## Problem

A patient who falls or faints alone may not be able to call for help.

## What we built

A bedside prototype on an Arduino board. It watches movement, sound and temperature, shows the state on a small screen, and uses a buzzer and LEDs to call for attention. A push button lets the patient ask for a doctor and also stops the alarm.

## How it works

- **Falls:** an MPU9250 accelerometer measures total acceleration. Above 1.5 g the screen shows "Fall or Fainted" and the buzzer keeps sounding until the button is pressed.
- **Sound:** a loud cough or sneeze lights an LED and shows "Need help?".
- **Temperature:** a DHT11 sensor drives three LEDs for hot (28 C or more), normal and cold (below 18 C).
- **Log:** every reading is also printed on the serial port.

## Results

The prototype was assembled on a breadboard and shown at a student event at KFUPM. No accuracy test was recorded, so there are no detection numbers to report.

It is a learning prototype, not a medical device. The thresholds were set by hand, and the program pauses its sensors while it shows a message. A next version would remove those pauses and test the fall threshold with real recordings.
