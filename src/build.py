#!/usr/bin/env python3
"""Builds the single-file index.html for Kyewa Studio Pilates by inlining
image assets from assets/ as base64 data URIs into src/template.html."""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
TEMPLATE = ROOT / "src" / "template.html"
OUTPUT = ROOT / "index.html"

WHATSAPP_URL = "https://wa.me/524425167452?text=Hola%2C%20quiero%20reservar%20una%20clase%20en%20Kyewa%20Studio%20Pilates"
TEL_URL = "tel:+524425167452"
MAPS_URL = (
    "https://www.google.com/maps/place/Kyewa+Studio+pilates/@20.596717,-100.3305727,17z/"
    "data=!4m15!1m8!3m7!1s0x85d35d004f224b19:0x8c1a6677a8be5cb1!2sKyewa+Studio+pilates!8m2!"
    "3d20.5967586!4d-100.3305586!10e5!16s%2Fg%2F11nr0y1021!3m5!1s0x85d35d004f224b19:"
    "0x8c1a6677a8be5cb1!8m2!3d20.5967586!4d-100.3305586!16s%2Fg%2F11nr0y1021"
    "?entry=ttu&g_ep=EgoyMDI2MDcxNS4wIKXMDSoASAFQAw%3D%3D"
)

IMAGE_ASSETS = {
    "LOGO_WORDMARK": "logo_wordmark.png",
    "FLOWER": "flower.png",
    "HERO": "hero.jpg",
    "ABOUT_LARGE": "about_large.jpg",
    "ABOUT_SMALL": "about_small.jpg",
    "GAL1": "gal1.jpg",
    "GAL2": "gal2.jpg",
    "GAL3": "gal3.jpg",
    "GAL4": "gal4.jpg",
}

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}


def data_uri(path: pathlib.Path) -> str:
    mime = MIME[path.suffix.lower()]
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def main() -> None:
    html = TEMPLATE.read_text(encoding="utf-8")

    for token, filename in IMAGE_ASSETS.items():
        html = html.replace("{{" + token + "}}", data_uri(ASSETS / filename))

    html = html.replace("{{WHATSAPP}}", WHATSAPP_URL)
    html = html.replace("{{TEL}}", TEL_URL)
    html = html.replace("{{MAPS_URL}}", MAPS_URL)

    OUTPUT.write_text(html, encoding="utf-8")
    size_kb = OUTPUT.stat().st_size / 1024
    print(f"Wrote {OUTPUT} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()
