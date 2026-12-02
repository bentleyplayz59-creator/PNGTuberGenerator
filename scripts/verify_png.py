from pathlib import Path
import struct

FILES = [
    Path("output/mouth-closed.png"),
    Path("output/mouth-open.png"),
]
SIGNATURE = b"\\x89PNG\\r\\n\\x1a\\n"
images = []

for path in FILES:
    if not path.is_file():
        raise SystemExit(f"Missing required PNG: {path}")

    data = path.read_bytes()
    if data[:8] != SIGNATURE:
        raise SystemExit(f"Invalid PNG signature: {path}")

    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (256, 256):
        raise SystemExit(f"Unexpected dimensions for {path}: {width}x{height}")

    color_type = data[25]
    if color_type == 6:
        pass  # RGBA: alpha is a native channel.
    elif color_type == 3 and b"tRNS" in data:
        pass  # Palette PNG with a transparency table; valid transparent emoji.
    else:
        raise SystemExit(f"PNG has no supported transparency channel: {path}")

    size = path.stat().st_size
    if size > 256 * 1024:
        raise SystemExit(f"Discord emoji exceeds 256 KB: {path} ({size} bytes)")

    images.append(data)
    print(f"Verified {path}: {width}x{height}, transparent PNG, {size} bytes")

if images[0] == images[1]:
    raise SystemExit("The mouth-open and mouth-closed PNGs are identical.")

print("Both Discord-ready PNGTuber expressions passed verification.")
