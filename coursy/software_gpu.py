"""Test build only: draws with Skia instead of Impeller. The runners' emulators have no GPU,
and their process died as soon as the app drew its first screens (run 52035893431)."""
from pathlib import Path

path = Path("android/app/src/main/AndroidManifest.xml")
source = path.read_text(encoding="utf-8")
anchor = "</application>"
if source.count(anchor) != 1 or "EnableImpeller" in source:
    raise SystemExit("software gpu: AndroidManifest.xml changed, update coursy/software_gpu.py")
tag = '<meta-data android:name="io.flutter.embedding.android.EnableImpeller" android:value="false" />\n    '
path.write_text(source.replace(anchor, tag + anchor), encoding="utf-8")
print("impeller: off")
