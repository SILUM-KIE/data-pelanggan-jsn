from pathlib import Path
import os, re

p = Path('android/app/build.gradle')
s = p.read_text()

if 'signingConfigs {' not in s:
    marker = '    buildTypes {'
    if marker not in s:
        raise SystemExit('Bagian buildTypes tidak ditemukan')

    signing = '''    signingConfigs {
        release {
            storeFile file("jsn-release.keystore")
            storePassword System.getenv("SIGNING_KEYSTORE_PASSWORD")
            keyAlias System.getenv("SIGNING_KEY_ALIAS")
            keyPassword System.getenv("SIGNING_KEY_PASSWORD")
        }
    }

'''
    s = s.replace(marker, signing + marker, 1)

pattern = r'(buildTypes\s*\{\s*release\s*\{)'
if not re.search(pattern, s):
    raise SystemExit('Konfigurasi release tidak ditemukan')

s = re.sub(
    pattern,
    r'\1\n            signingConfig signingConfigs.release',
    s,
    count=1
)

run_number = os.environ.get('GITHUB_RUN_NUMBER', '1')
s, count = re.subn(
    r'versionCode\s+\d+',
    'versionCode ' + run_number,
    s,
    count=1
)

if count == 0:
    raise SystemExit('versionCode tidak ditemukan')

p.write_text(s)
print('Konfigurasi berhasil dipasang.')
