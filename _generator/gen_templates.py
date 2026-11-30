"""Собирает демо по шаблонам «minimal» и «dark».

Запуск: python gen_templates.py configs\\nailslook.json configs\\mezhdu.json ...
"""
import json
import shutil
import sys
from pathlib import Path

import templates

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent
PHOTOS = ROOT / "photos"
OLD_IMG = Path(r"C:\Yan\Projects\lavanda_site\img")
VENDOR = Path(r"C:\Yan\Projects\lavanda_site\vendor")


def used_images(cfg):
    ph = cfg["photos"]
    names = {ph["hero"], ph["contacts"], *ph["about"], *ph["gallery"]}
    names |= {s["img"] for s in cfg["services"] if s.get("img")}
    if cfg.get("special"):
        names.add(cfg["special"]["img"])
    return names


def build(cfg):
    render = {"minimal": templates.render_minimal, "dark": templates.render_dark}[cfg["template"]]
    page = render(cfg)
    assert "\u2014" not in page and "\u2013" not in page, "в тексте есть длинное тире"
    out = OUT / cfg["slug"]
    (out / "img").mkdir(parents=True, exist_ok=True)
    (out / "vendor").mkdir(exist_ok=True)
    shutil.copy2(VENDOR / "lucide.min.js", out / "vendor" / "lucide.min.js")
    for n in used_images(cfg):
        src = PHOTOS / f"{n}.jpg"
        if not src.exists():
            src = OLD_IMG / f"{n}.jpg"
        assert src.exists(), f"нет фото {n}"
        shutil.copy2(src, out / "img" / f"{n}.jpg")
    (out / "index.html").write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print("готово:", build(json.loads(Path(p).read_text(encoding="utf-8"))))
