Pod::Spec.new do |s|
  s.name           = 'CloudProgress'
  s.version        = '1.0.0'
  s.summary        = "Keeps the learner's progress in their own iCloud"
  s.description    = s.summary
  s.license        = 'MIT'
  s.author         = 'shakumaku.org'
  s.homepage       = 'https://learn.shakumaku.org'
  s.platforms      = { :ios => '16.4' }
  s.swift_version  = '5.9'
  s.source         = { git: '' }
  s.static_framework = true
  s.dependency 'ExpoModulesCore'
  s.pod_target_xcconfig = { 'DEFINES_MODULE' => 'YES' }
  s.source_files = '**/*.{h,m,swift}'
end
