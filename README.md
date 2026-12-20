# Data Pelanggan JSN

Repositori terpisah untuk aplikasi manajemen data pelanggan RT/RW Net JSN (Capacitor + GitHub Actions).

## Isi Utama
- `www/index.html`: CRUD pelanggan, rekapan bulanan, filter `Siap Isolir`, `Copy IP Isolir`, `Hapus` pelanggan, backup/restore JSON, import CSV, dan export PDF landscape (`jsPDF` + `autoTable`).
- `capacitor.config.json`: `appId` terpisah (`com.jsn.pelanggan`) agar tidak bentrok dengan APK kwitansi.
- `.github/workflows/build-apk.yml`: build otomatis `app-debug.apk`.
