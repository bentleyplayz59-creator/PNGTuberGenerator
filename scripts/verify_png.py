from pathlib import Path
import struct

files = [Path("output/mouth-closed.png"), Path("output/mouth-open.png")]
images = []

for path in files:
    if not path.is_file():
        raise SystemExit(f"Missing required PNG: {path}")
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"Invalid PNG signature: {path}")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (256, 256):
        raise SystemExit(f"Unexpected dimensions for {path}: {width}x{height}")
    if data[25] != 6:
        raise SystemExit(f"PNG does not contain an RGBA alpha channel: {path}")
    images.append(data)
    if path.stat().st_size > 256 * 1024:
        raise SystemExit(f"Discord emoji exceeds 256 KB: {path} ({path.stat().st_size} bytes)")
    print(f"Verified {path}: {width}x{height}, RGBA PNG, {path.stat().st_size} bytes")

if images[0] == images[1]:
    raise SystemExit("The mouth-open and mouth-closed PNGs are identical.")

print("Both PNGTuber expressions were generated and are different.")
