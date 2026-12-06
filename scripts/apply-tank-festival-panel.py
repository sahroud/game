from pathlib import Path

p = Path("TankAndroid/app/src/main/assets/Tank.html")
s = p.read_text(encoding="utf-8")

old_css = """#over{position:fixed;inset:0;display:none;place-items:center;background:#000a;z-index:5}
.panel{background:#171d18;color:white;text-align:center;padding:25px 34px;border:2px solid #9a2929;border-radius:16px;box-shadow:0 8px 32px #000;font-size:34px}
.panel small{display:block;font-size:15px;margin:12px 0 20px;color:#ddd}
button{border:0;border-radius:10px;padding:11px 24px;background:#1976d2;color:#fff;font-size:19px}"""

new_css = """#over{position:fixed;inset:0;display:none;place-items:center;background:radial-gradient(circle at 50% 35%,#263b36dd,#050908f2 78%);backdrop-filter:blur(5px);z-index:5;padding:20px}
.panel{position:relative;isolation:isolate;overflow:hidden;width:min(92vw,460px);background:linear-gradient(155deg,#1d302b 0%,#101b1a 55%,#111522 100%);color:#fff;text-align:center;padding:clamp(22px,5vw,34px);border:1px solid #d5b66b;border-radius:24px;box-shadow:0 18px 65px #000b,0 0 0 5px #d5b66b20,inset 0 1px #ffffff24;font-size:clamp(27px,7vw,38px)}
.panel:before{content:"";position:absolute;inset:0;z-index:-1;opacity:.22;background:repeating-linear-gradient(135deg,transparent 0 18px,#d8bb7130 19px 20px)}
.panel .defeat-mark{display:grid;place-items:center;width:68px;height:68px;margin:0 auto 13px;border:2px solid #d8b96d;border-radius:50%;color:#f3cf7c;font-size:36px;box-shadow:0 0 24px #d8b96d35}
.panel .defeat-title{font-weight:900;letter-spacing:-1px;color:#ffe4a0;text-shadow:0 3px 14px #000;font-size:1.05em}
.panel .defeat-desc{display:block;font-size:clamp(14px,3.8vw,17px);line-height:1.9;margin:12px 0 18px;color:#e0e9e3}
.panel .festival{margin:18px 0 17px;padding:14px 10px 12px;border-top:1px solid #d8b96d99;border-bottom:1px solid #d8b96d99;background:#d8b96d0d}
.panel .festival-name{font-size:clamp(17px,4.7vw,22px);font-weight:900;color:#f5d68e;line-height:1.8;text-shadow:0 2px 9px #000}
.panel .producer{font-size:clamp(14px,3.8vw,17px);font-weight:700;color:#fff;margin-top:5px}
.panel .producer strong{color:#f5d68e}
.panel .restart-note{font-size:12px;color:#aebeb7;margin:12px 0 0}
button{border:1px solid #f4d58b;border-radius:12px;padding:12px 28px;background:linear-gradient(135deg,#d9b866,#a97b2f);color:#17211d;font-weight:900;font-size:18px;box-shadow:0 5px 18px #0006}\n#over{padding:12px;overflow-y:auto;overscroll-behavior:contain}\n.panel{max-height:calc(100vh - 24px);max-height:calc(100dvh - 24px);overflow-y:auto;padding:clamp(16px,4vw,26px);font-size:clamp(22px,6vw,32px)}\n.panel .defeat-mark{width:54px;height:54px;font-size:29px;margin-bottom:9px}\n.panel .defeat-desc{line-height:1.7;margin:9px 0 12px}\n.panel .festival{margin:12px 0;padding:10px 8px}\n.panel .restart-note{margin-top:8px}\n@media(max-height:650px){.panel{padding:12px 16px}.panel .defeat-mark{width:42px;height:42px;font-size:23px;margin-bottom:5px}.panel .festival{margin:7px 0;padding:6px}.panel .defeat-desc{margin:5px 0 7px;line-height:1.5}.panel .restart-note{display:none}button{padding:9px 22px}}"""

old_panel = '<div id="over"><div class="panel">باختی! 💥<small>تانک آبی از بین رفت... یادت باشه لمس/کلیک: شلیک به جهت لمس • دوبار لمس: حرکت به آن نقطه </small><button onclick="location.reload()">دوباره بازی</button></div></div>'
new_panel = '<div id="over"><div class="panel"><div class="defeat-mark">✦</div><div class="defeat-title">پایان نبرد</div><small class="defeat-desc">تانک آبی از میدان خارج شد؛ اما هر شکست، آغاز تجربه‌ای تازه برای پیروزی بعدی است.</small><div class="festival"><div class="festival-name">جشنواره فرهنگی و هنری ۱۴۰۵</div><div class="producer">تهیه‌کننده: <strong>علی نوری</strong></div></div><button onclick="location.reload()">شروع دوباره</button><div class="restart-note">برای یک نبرد تازه آماده‌ای؟</div></div></div>'

if old_css not in s or old_panel not in s:
    raise SystemExit("Expected original game-over panel was not found; refusing to alter an unexpected source file.")

s = s.replace(old_css, new_css, 1).replace(old_panel, new_panel, 1)
p.write_text(s, encoding="utf-8")
print("Festival credit panel applied.")


# Keep Android aligned with the portrait-first responsive HTML game.
manifest = Path("TankAndroid/app/src/main/AndroidManifest.xml")
manifest_text = manifest.read_text(encoding="utf-8")
manifest_text = manifest_text.replace('android:screenOrientation="sensorLandscape"', 'android:screenOrientation="portrait"')
if 'android:screenOrientation="portrait"' not in manifest_text:
    raise SystemExit("Could not set Android activity to portrait orientation.")
manifest.write_text(manifest_text, encoding="utf-8")

activity = Path("TankAndroid/app/src/main/java/ir/sahroud/tank/MainActivity.java")
activity_text = activity.read_text(encoding="utf-8")
activity_text = activity_text.replace(
    "View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_LAYOUT_STABLE |\\n            View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN",
    "View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY"
)
activity.write_text(activity_text, encoding="utf-8")
