"""Language-dependent media files (the NFOs; art is shared) live in build/lang/<en|es>/, mirroring build/media; the active
language's copy is laid over build/media (stdlib only: used by build-media.py and provision.py)."""
import shutil
from pathlib import Path

BUILD = Path(__file__).resolve().parent / "build"
MEDIA = BUILD / "media"
LANG = BUILD / "lang"
LANGS = ("en", "es")


def apply_language(lang: str) -> None:
    src = LANG / lang
    if not src.is_dir():
        raise SystemExit(f"no {src}: run demo-server.sh media")
    for f in src.rglob("*"):
        if f.is_file():
            dest = MEDIA / f.relative_to(src)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, dest)   # a new mtime, so Jellyfin re-reads the image
