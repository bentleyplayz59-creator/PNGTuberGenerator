# PNGTuber Generator

Creates two matching transparent PNGTuber sprites in a softly rendered, dimensional illustration style.

## Output
- mouth-closed.png: closed-mouth expression.
- mouth-open.png: open-mouth expression.

Both are 1024 x 1024 transparent PNGs. The blonde male avatar has softly shaded skin, dimensional blonde hair, detailed eyes, and a blue hoodie. Both images share the same design and alignment; only the mouth expression changes.

## Run
1. Open the Actions tab.
2. Select Generate PNGTuber Avatars.
3. Select Run workflow.
4. Download the PNGTuber-Avatars artifact after the run succeeds.

The workflow also runs automatically when the generator script or workflow changes on main.

## Run locally
    python -m pip install cairosvg
    python scripts/generate.py
