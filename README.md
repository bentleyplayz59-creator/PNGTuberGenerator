# PNGTuber Generator

This repository creates two matching transparent PNGTuber expressions and packages them for Discord.

## Avatar design

The built-in illustrated avatar includes blonde braided hair, light-blue eyes, a short beard, headphones, a dark purple racing jacket with purple accents, a patterned shirt, a Cuban chain, baggy blue jeans, and sneakers. The renderer creates a full-body 512×512 character illustration with a readable face.

## Build

1. Open the **Actions** tab.
2. Select **Generate PNGTuber Avatar**.
3. Select **Run workflow**.
4. Download the **PNGTuber-Discord-Emotes** artifact after the run succeeds.

The workflow uses a deterministic SVG illustration renderer and CairoSVG. It no longer depends on generated Ara3D models or a Blender installation.

## Outputs

- `generated/discord-mouth-closed.png`"éİyø§yÔ closed-mouth expression.
- `generated/discord-mouth-open.png`+§uçâçT open-mouth expression.
- `generated/PNGTuber-Discord-Emotes.zip` ºw^~)Şt both PNG files.

Both expressions share the same character artwork and differ only in the mouth. The validation step checks PNG signatures, 512×512 dimensions, transparency, Discord's 256 KB per-image limit, and that the two images are not identical.

## Customization

Edit `scripts/render_avatar.py` to change the illustration's colors, clothing details, face, hair, accessories, or proportions. The avatar is authored as SVG and rasterized to transparent PNG.
