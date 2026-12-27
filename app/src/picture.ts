import { File, Paths } from 'expo-file-system';
// the "legacy" call is the one made for add-only access; the newer one reads the library back
import { requestPermissionsAsync, saveToLibraryAsync } from 'expo-media-library/legacy';
import { SITE } from './store';

/** Saves the site's picture of a story to the phone's photos. Returns the title and text to show. */
export async function savePicture(path: string): Promise<[string, string]> {
  try {
    const permission = await requestPermissionsAsync(true); // add only: the app never sees the user's photos
    if (!permission.granted) {
      return ['لم تُحفظ الصورة', 'اسمح للتطبيق بإضافة الصور من إعدادات الهاتف، ثم حاول مرة أخرى.'];
    }
    const file = await File.downloadFileAsync(SITE + path, new File(Paths.cache, path.replace(/^.*\//, '')), {
      idempotent: true,
    });
    await saveToLibraryAsync(file.uri);
    file.delete();
    return ['تم الحفظ', 'ستجد صورة الخبر في ألبوم الصور.'];
  } catch {
    return ['لم تُحفظ الصورة', 'تأكد من الإنترنت ثم حاول مرة أخرى.'];
  }
}
