# PARDIS Android

Standalone Android WebView app for the PARDIS application.

- Display name: پردیس | PARDIS
- Application ID: `com.sahroud.pardis` (independent from Tasbih)
- Minimum Android: 6.0 (API 23)
- Target SDK: 35
- Version: 1.0.0 (versionCode 1)
- Uses the published PARDIS site: https://sahroud.github.io/game/pardis/
- JavaScript, DOM storage, audio playback and optional location permission are enabled.
- Android Back navigates the in-app WebView history.
- The HTML/PWA website and Tasbih app remain separate and unchanged.

Build a debug APK from this directory with Gradle 8.7 and JDK 17:

```bash
gradle assembleDebug
```

APK output: `app/build/outputs/apk/debug/app-debug.apk`

The GitHub Actions workflow builds and publishes the APK automatically.
