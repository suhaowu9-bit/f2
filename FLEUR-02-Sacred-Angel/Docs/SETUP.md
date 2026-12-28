# FLEUR-02 — Windows setup

Last checked: 2026-12-28

## Recommended toolchain

- Blender 4.5 LTS, Windows x64 (use the official stable installer, not a daily/alpha build).
- Timbre for mod library management and preview.
- Overtone, installed and updated by Timbre, for in-game rendering on DirectX 12.

## Official downloads and guides

- Blender: https://www.blender.org/download/
- Blender official build index: https://builder.blender.org/download/daily/
- Timbre / Overtone: https://tonewright.dev/
- Timbre getting started: https://tonewright.dev/getting-started.html
- Creating a mod: https://tonewright.dev/create-a-mod.html

## Installation order

1. Install Blender 4.5 LTS for Windows x64.
2. Start Blender once and confirm it opens normally.
3. Install Timbre from the official Tonewright site. Timbre installs Overtone for you.
4. In Timbre, locate the Wuthering Waves game installation and use DirectX 12.
5. Do not install a separate Overtone package unless the official guide specifically instructs you to.

## Hardware notes

The project machine profile recorded for planning is Windows 10, Radeon RX 7800 XT (16 GB VRAM), and 32 GB RAM. This is a reasonable workstation profile for Blender modelling. Actual viewport/render performance still depends on the driver, scene complexity and Blender version. For AMD, test the available HIP device in Blender after installation; do not assume it is active until it appears in Preferences > System.

## Important workflow and safety notes

- Timbre / Overtone are beta tools and their official guide warns that mods may violate the game's terms and can lead to account restrictions. Use at your own risk; do not use mods in competitive or account-sensitive contexts.
- Overtone's guide describes a DirectX 12 workflow.
- The FLEUR-02 starter script creates generic blockout geometry only. It is not a finished character replacement and does not include the game's character mesh, skeleton, UVs or final textures.
- Use only game assets and third-party assets you are authorized to use. Do not attempt to bypass anti-cheat or modify gameplay values.

## Next production steps

1. Install and verify Blender.
2. Install Timbre and verify that it can launch the game with Overtone, if you choose to accept the account risk.
3. Use an authorized character model/dump and the official mod-creation workflow.
4. Build the outfit as separate, named pieces: bodice, waist, skirt layers, feather accessories, leg accessories and boots.
5. Test materials, transparency, weights and clipping before packaging.
