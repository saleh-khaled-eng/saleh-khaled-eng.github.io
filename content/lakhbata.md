---
order: 8
hidden: true
title: "Lakhbata"
summary: "An Arabic party trivia game where everyone types on their phone and the keyboard keeps scrambling."
year: 2026
tags: [JavaScript, Cloudflare Workers, Durable Objects, WebSockets, Arabic UI]
role: "Creator, built with AI coding assistance"
team: "solo"
repo: https://github.com/saleh-khaled-eng/lakhbata
---

## Idea

Most trivia games are multiple choice. In Lakhbata ("mix-up" in Arabic) players type the answer, and the game scrambles the keyboard while they race.

## What I built

A browser game for 2 to 16 players. One screen shows the game, and each player joins from a phone with a room code. There is nothing to install.

## How it works

- Everyone gets the same question at the same moment, and the fastest correct answer scores most.
- The game draws its own Arabic keyboard, which can be normal, partly shuffled, fully shuffled or moving.
- Players hold cards to attack others or protect themselves.
- Answer matching accepts normal differences in Arabic spelling, such as hamza forms, tashkeel and the leading "ال".
- The server runs on Cloudflare Workers. Each room is one Durable Object that keeps the state and talks to the phones over WebSockets. The front end is plain JavaScript with no framework.

## Results

- 600 questions in 20 categories.
- 90 automated tests, all passing, plus a simulation that plays full games with bots.

The code was written with AI coding assistance.
