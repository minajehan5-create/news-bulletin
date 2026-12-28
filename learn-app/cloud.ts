// The learner's progress in their own iCloud. Expo Go and Android have no such module: progress then stays on the phone.
import { requireOptionalNativeModule } from 'expo';

type Cloud = {
  read(): string | null;
  write(value: string): void;
  addListener(event: 'onChange', listener: () => void): { remove(): void };
};

export const cloud = requireOptionalNativeModule<Cloud>('CloudProgress');

export const giveToPage = (code: string | null, now: boolean) =>
  `window.appProgress&&window.appProgress.take(${JSON.stringify(code)},${now});true;`;
