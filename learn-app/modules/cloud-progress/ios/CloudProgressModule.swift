import ExpoModulesCore
import Foundation

/// One text in the learner's own iCloud (key-value storage). Without iCloud it simply stays on the phone.
public class CloudProgressModule: Module {
  private let key = "progress"
  private var observer: NSObjectProtocol?

  public func definition() -> ModuleDefinition {
    Name("CloudProgress")
    Events("onChange")

    Function("read") { () -> String? in
      return NSUbiquitousKeyValueStore.default.string(forKey: self.key)
    }

    Function("write") { (value: String) in
      NSUbiquitousKeyValueStore.default.set(value, forKey: self.key)
    }

    OnStartObserving {
      self.observer = NotificationCenter.default.addObserver(
        forName: NSUbiquitousKeyValueStore.didChangeExternallyNotification,
        object: NSUbiquitousKeyValueStore.default,
        queue: .main
      ) { [weak self] _ in
        self?.sendEvent("onChange", [:])
      }
      NSUbiquitousKeyValueStore.default.synchronize()
    }

    OnStopObserving {
      if let observer = self.observer {
        NotificationCenter.default.removeObserver(observer)
      }
      self.observer = nil
    }
  }
}
