from pathlib import Path
import os
import re

p = Path("android/app/build.gradle")
s = p.read_text(encoding="utf-8")

# Pastikan GitHub Secrets tersedia
for name in [
    "SIGNING_KEYSTORE_PASSWORD",
    "SIGNING_KEY_ALIAS",
    "SIGNING_KEY_PASSWORD",
]:
    if not os.environ.get(name):
        raise SystemExit(f"Secret {name} belum diisi")

# Tambahkan signingConfigs di dalam blok android
if not re.search(r'\bsigningConfigs\s*\{', s):
    match = re.search(r'\bandroid\s*\{', s)
    if not match:
        raise SystemExit("Blok android tidak ditemukan")

    block = """
    signingConfigs {
        release {
            storeFile file("jsn-release.keystore")
            storePassword System.getenv("SIGNING_KEYSTORE_PASSWORD")
            keyAlias System.getenv("SIGNING_KEY_ALIAS")
            keyPassword System.getenv("SIGNING_KEY_PASSWORD")
        }
    }
"""
    s = s[:match.end()] + block + s[match.end():]

# Pasang signing pada buildTypes.release
match = re.search(r'\bbuildTypes\s*\{', s)
if not match:
    raise SystemExit("Blok buildTypes tidak ditemukan")

release = re.search(r'\brelease\s*\{', s[match.end():])
if not release:
    raise SystemExit("Blok release tidak ditemukan")

start = match.end() + release.end()
end = s.find("}", start)

if end == -1:
    raise SystemExit("Penutup blok release tidak ditemukan")

body = s[start:end]

if not re.search(r'\bsigningConfig\s+signingConfigs\.release\b', body):
    s = s[:start] + "\n            signingConfig signingConfigs.release\n" + s[start:]

# Naikkan versionCode
run = os.environ.get("GITHUB_RUN_NUMBER")
if not run:
    raise SystemExit("GITHUB_RUN_NUMBER tidak tersedia")

s, count = re.subn(
    r'\bversionCode\s+\d+\b',
    "versionCode " + run,
    s,
    count=1
)

if count == 0:
    raise SystemExit("versionCode tidak ditemukan")

p.write_text(s, encoding="utf-8")
print("Konfigurasi signing Release berhasil dipasang.")
