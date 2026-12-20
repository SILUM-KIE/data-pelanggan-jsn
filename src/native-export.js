import { Filesystem, Directory } from '@capacitor/filesystem';
import { Share } from '@capacitor/share';

// Jembatan native untuk menyimpan file ekspor di Android dan membuka lembar Bagikan.
window.jsnSaveFile = async ({ filename, base64 }) => {
  if (!filename || !base64) throw new Error('Nama file atau isi file kosong.');
  const saved = await Filesystem.writeFile({
    path: filename,
    data: base64,
    directory: Directory.Cache
  });
  await Share.share({
    title: filename,
    files: [saved.uri],
    dialogTitle: 'Bagikan atau simpan file'
  });
  return true;
};
