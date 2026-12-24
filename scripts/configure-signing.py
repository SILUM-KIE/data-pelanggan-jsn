from pathlib import Path
import os
import re

p = Path("android/app/build.gradle")
s = p.read_text()

# Pastikan signingConfigs tersedia
if "signingConfigs" not in s:
    s = re.sub(
        r'android\s*\{',
        '''android {
    signingConfigs {
        release {
            storeFile file("jsn-release.keystore")
            storePassword System.getenv("SIGNING_KEYSTORE_PASSWORD")
            keyAlias System.getenv("SIGNING_KEY_ALIAS")
            keyPassword System.getenv("SIGNING_KEY_PASSWORD")
        }
    }
''',
        s,
        count=1
    )

# Pasang signing pada build release
s = re.sub(
    r'(release\s*\{)',
    r'\1\n            signingConfig signingConfigs.release',
    s,
    count=1
)

# Naikkan versionCode
run_number = os.environ["GITHUB_RUN_NUMBER"]
s, count = re.subn(
    r'versionCode\s+\d+',
    'versionCode ' + run_number,
    s,
    count=1
)

p.write_text(s)
print("Signing APK berhasil dikonfigurasi.")
