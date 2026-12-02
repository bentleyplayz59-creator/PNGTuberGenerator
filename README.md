# PNGTuber Generator

This repository builds a realistic, 3D-rendered human PNGTuber avatar and exports two matching transparent PNG files:

- `mouth-closed.png`  neutral, closed-mouth expression.
- `mouth-open.png`  the same avatar with the jaw-open facial blend shape enabled.

## Character design

The starter character is a young adult male with short blonde hair, a light skin tone, blue eyes and a dark blue casual shirt. Both PNGs are rendered from the same rigged 3D model, with the same camera, lighting, framing and materials. Only the jaw expression changes.

## Build

1. Open the **Actions** tab.
2. Select **Generate Realistic PNGTuber Avatar**.
3. Select **Run workflow**.
4. When the run succeeds, download the **PNGTuber-Realistic-Avatar** artifact.

The workflow uses [Ara 3D Gen](https://github.com/olatunde85/3d-gen) to generate a realistic rigged human from the CC0 MakeHuman character dataset, then uses Blender to render the facial expressions. The model and character data are downloaded during the workflow; large third-party model assets are not committed to this repository.

## Licensing

Ara 3D Gen's source code is MIT-licensed. Its MakeHuman-derived character assets are released under CC0 1.0. The upstream project documents the asset provenance and licenses in its [asset license notice](https://github.com/olatunde85/3d-gen/blob/main/scripts/ASSETS_LICENSE.txt). Blender is used as the rendering application. See the upstream notices for any separately licensed components.

## Configuration

Edit `config/avatar.json` to adjust the character's appearance. The current settings request blonde hair, a light skin tone, blue eyes and a neutral facial expression. The renderer uses the imported model's `jawOpen` facial blend shape to create the second PNG.
