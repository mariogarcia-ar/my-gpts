"""Builds dist/my-gpts-kit from the sources, without keeping copies."""
import shutil
from pathlib import Path

root = Path(__file__).resolve().parent.parent
out = root / "dist" / "my-gpts-kit"
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(root / ".github" / "skills", out / "skills")
shutil.copy(root / "plugin" / "plugin.json", out / "plugin.json")
print(out)
