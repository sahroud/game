# حمله تاسی — Android

- شناسهٔ برنامه برای حفظ امکان به‌روزرسانی نصب قبلی: `ir.alinoori.hamletasi`
- حداقل نسخهٔ اندروید: Android 7.0 (API 24)
- نسخهٔ انتشار: 1.1 (versionCode 2)
- فایل بازی از `hamle-tasi/index.html` در زمان ساخت به assets منتقل می‌شود.
- کلید امضای خصوصی هرگز در مخزن قرار نمی‌گیرد.

برای ساخت نسخهٔ قابل نصب روی نسخهٔ قبلی، این GitHub Actions Secrets را در مخزن تنظیم کنید:
`ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`.
نام مستعار کلید قبلی: `hamletasi`.
