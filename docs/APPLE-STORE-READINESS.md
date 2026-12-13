# Apple App Store readiness for YACHT 2.1.8

Assessed December 13, 2026 with Xcode 27.2. **Neither store has a submission-ready build.** The macOS release is a Developer ID direct download. This assessment covers source, build destinations, and local checks. It does not include an App Store Connect submission or review.

## Mac App Store

The Yacht scheme targets macOS 14 and later. Its Help menu links to the [privacy policy](../PRIVACY.md), and the bundle declares the Utilities category. The direct-download app still embeds Sparkle and has no App Sandbox entitlement. [Apple’s review guidelines, section 2.4.5](https://developer.apple.com/app-store/review/guidelines/#hardware-compatibility) require sandboxing and App Store updates.

Before submission, a dedicated Store configuration needs to do the following.

1. Remove Sparkle, its embedded helpers, feed settings, update commands and preferences from the Store build. Preserve authenticated update checks in the direct-download build.
2. Enable App Sandbox and user-selected read/write access. Test CSV and TSV import, drag and drop, Finder opening, export, overwrite and batch conversion under sandbox restrictions. Request access to the destination folder for batches. Replace persisted paths in `Preferences.swift` with security-scoped bookmarks where files must reopen across launches. Test stale bookmarks, denied access, and preset migration from outside the container. See [Apple’s file access guidance](https://developer.apple.com/documentation/security/accessing-files-from-the-macos-app-sandbox).
3. Configure distribution signing and provisioning for the Store target, archive it in Xcode, inspect entitlements and embedded code, and validate the archive for App Store Connect. Test clean installation and migration on Apple Silicon and Intel.

## iOS App Store

The Xcode project and Swift package expose only a macOS application. The Rust binding passes `cargo check --locked -p yacht-ffi --target aarch64-apple-ios --target aarch64-apple-ios-sim`. This verifies compilation of the shared library code only.

An iOS release needs an iOS app target, device and simulator linkage for the Rust library, an interface independent of AppKit, and a document picker and export flow that respect security-scoped access. Test on device and simulator, including VoiceOver, Dynamic Type, file-provider access, cancellation and backgrounding. Select the deployment target and supported device families, then provision, archive and validate the signed app against [Apple’s current submission requirements](https://developer.apple.com/support/upcoming-requirements/).

## Both stores

Review first-party and dependency privacy manifests, including applicable required-reason APIs, against the final archive. Reconcile App Store Connect privacy answers with the actual Store build. Provide working support and privacy URLs, an accessible in-app privacy link, screenshots, age rating, export compliance information and review instructions. Confirm redistribution rights for the final dependency set and Store terms before submission.

See [privacy manifest files](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files), [App Store privacy details](https://developer.apple.com/app-store/app-privacy-details/) and [App Review Guidelines section 5.1.1](https://developer.apple.com/app-store/review/guidelines/#privacy).
