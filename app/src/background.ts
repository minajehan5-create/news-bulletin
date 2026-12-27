// Now and then the phone lets the app fetch the news while it is closed, so the next reminder names a new story.
import Constants, { ExecutionEnvironment } from 'expo-constants';
import { Platform } from 'react-native';
import { load } from './store';

const TASK = 'fresh-news';

// Expo Go and the web lack this feature, and loading its package there could stop the app: hence require, not import
if (Platform.OS !== 'web' && Constants.executionEnvironment !== ExecutionEnvironment.StoreClient) {
  const BackgroundTask = require('expo-background-task') as typeof import('expo-background-task');
  const TaskManager = require('expo-task-manager') as typeof import('expo-task-manager');
  TaskManager.defineTask(TASK, async () => {
    try {
      await load();
      return BackgroundTask.BackgroundTaskResult.Success;
    } catch {
      return BackgroundTask.BackgroundTaskResult.Failed;
    }
  });
  BackgroundTask.registerTaskAsync(TASK, { minimumInterval: 120 }).catch(() => {});
}
