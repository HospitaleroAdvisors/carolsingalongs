#!/usr/bin/env python3
"""Prepare a photo for the website.

Usage:
    python3 tools/prep_photo.py INPUT OUTPUT.jpg [MAX_LONG_EDGE_PX]

What it does:
  - applies the camera's rotation so the photo is the right way up
  - shrinks it so the longest side is at most MAX_LONG_EDGE_PX (default 1600)
  - saves a compressed JPEG with ALL metadata removed (this includes GPS location,
    camera details and timestamps that phones embed in photos)

The original file is never changed. Keep originals OUT of this public repository;
only commit the prepared copy.
"""
import sys
from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    max_edge = int(sys.argv[3]) if len(sys.argv) > 3 else 1600
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert('RGB')
        im.thumbnail((max_edge, max_edge), Image.LANCZOS)
        # saving without passing exif= or icc_profile= drops all metadata
        im.save(dst, 'JPEG', quality=85, optimize=True, progressive=True)
        print(f'{dst}: {im.size[0]}x{im.size[1]}')


if __name__ == '__main__':
    main()
