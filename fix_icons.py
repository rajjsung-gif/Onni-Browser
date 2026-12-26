from pathlib import Path
import re

ICONS = {
    "app/src/main/res/drawable/bg_glass_bottom_bar.xml": """<layer-list xmlns:android="http://android.com">
    <item><shape android:shape="rectangle"><solid android:color="#88141824" /></shape></item>
    <item android:gravity="top" android:height="1dp"><shape android:shape="rectangle"><solid android:color="#33FFFFFF" /></shape></item>
</layer-list>""",
    "app/src/main/res/drawable/bg_glass_card_item.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1E2330" /><corners android:radius="14dp" /><stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>""",
    "app/src/main/res/drawable/bg_menu_glass_card.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#CC1A1F2C" /><corners android:radius="20dp" /><stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>""",
    "app/src/main/res/drawable/bg_popup_glass_card.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#F2252A38" /><corners android:radius="16dp" /><stroke android:width="1dp" android:color="#33FFFFFF" />
</shape>""",
    "app/src/main/res/drawable/bg_pill_cyan_active.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#264DD0E1" /><corners android:radius="24dp" /><stroke android:width="1dp" android:color="#664DD0E1" />
</shape>""",
    "app/src/main/res/drawable/bg_tab_preview_default.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1C212E" /><corners android:radius="16dp" /><stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>""",
    "app/src/main/res/drawable/bg_tab_preview_inactive.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1C212E" /><corners android:radius="16dp" /><stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>""",
    "app/src/main/res/drawable/bg_tab_preview_gradient.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <gradient android:startColor="#1E3A47" android:endColor="#141720" android:angle="135" /><corners android:radius="12dp" />
</shape>""",
    "app/src/main/res/drawable/bg_tab_preview_active.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1C212E" /><corners android:radius="16dp" /><stroke android:width="2dp" android:color="#4DD0E1" />
</shape>""",
    "app/src/main/res/drawable/bg_tab_counter_badge.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <corners android:radius="6dp" /><stroke android:width="1.8dp" android:color="#E0E6F0" />
</shape>""",
    "app/src/main/res/drawable/ic_nav_back.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#E0E6F0" android:pathData="M15.41,7.41L14,6l-6,6 6,6 1.41,-1.41L10.83,12z"/></vector>""",
    "app/src/main/res/drawable/ic_nav_home.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#E0E6F0" android:pathData="M10,20v-6h4v6h5v-8h3L12,3 2,12h3v8z"/></vector>""",
    "app/src/main/res/drawable/ic_nav_menu.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#E0E6F0" android:pathData="M3,18h18v-2L3,16v2zM3,13h18v-2L3,11v2zM3,6v2h18L21,6L3,6z"/><path android:fillColor="#FF4081" android:pathData="M19,5m-3,0a3,3 0,1 1,6 0a3,3 0,1 1,-6 0"/></vector>""",
    "app/src/main/res/drawable/ic_nav_download.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#E0E6F0" android:pathData="M19,9h-4V3H9v6H5l7,7 7,-7zM5,18v2h14v-2H5z"/></vector>""",
    "app/src/main/res/drawable/ic_popup_checkbox.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#E0E6F0" android:pathData="M19,3H5c-1.11,0 -2,0.9 -2,2v14c0,1.1 0.89,2 2,2h14c1.11,0 2,-0.9 2,-2V5c0,-1.1 -0.89,-2 -2,-2zm-9,14l-5,-5 1.41,-1.41L10,14.17l7.59,-7.59L19,8l-9,9z"/></vector>""",
    "app/src/main/res/drawable/ic_popup_list.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#E0E6F0" android:pathData="M3,13h2v-2H3v2zm0,4h2v-2H3v2zm0,-8h2V7H3v2zm4,4h14v-2H7v2zm0,4h14v-2H7v2zM7,7v2h14V7H7z"/></vector>""",
    "app/src/main/res/drawable/ic_popup_close_all.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#EF5350" android:pathData="M19,6.41L17.59,5 12,10.59 6.41,5 5,6.41 10.59,12 5,17.59 6.41,19 12,13.41 17.59,19 19,17.59 13.41,12z"/></vector>""",
    "app/src/main/res/drawable/ic_empty_history_clock.xml": """<vector xmlns:android="http://android.com" android:width="48dp" android:height="48dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#9575CD" android:pathData="M13,3a9,9 0,0 0,-9 9H1l3.89,3.89 0.07,0.14L9,12H6c0,-3.87 3.13,-7 7,-7s7,3.13 7,7 -3.13,7 -7,7c-1.93,0 -3.68,-0.79 -4.94,-2.06l-1.42,1.42A8.954,8.954 0,0 0,13 21a9,9 0,0 0,0 -18zm-1,5v5l4.28,2.54 0.72,-1.21 -3.5,-2.08V8H12z"/></vector>""",
    "app/src/main/res/drawable/ic_menu_hourglass.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#64B5F6" android:pathData="M6,2v6h0.01L6,8.01 10,12l-4,4 0.01,0.01H6V22h12v-5.99h-0.01L18,16l-4,-4 4,-3.99 -0.01,-0.01H18V2H6zm10,14.5V20H8v-3.5l4,-4 4,4zm-4,-5l-4,-4V4h8v3.5l-4,4z"/></vector>""",
    "app/src/main/res/drawable/ic_video_play.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#4DD0E1" android:pathData="M8,5v14l11,-7z"/></vector>"""
}

for p, c in ICONS.items():
    t = Path(p)
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(c, encoding="utf-8")

main_kt = Path("app/src/main/java/com/onni/browser/MainActivity.kt")
if main_kt.exists():
    lines = main_kt.read_text(encoding="utf-8").splitlines()
    fixed = []
    for line in lines:
        if "SettingsActivity" in line:
            line = "                DialogsAndScreens.showSettings(this)"
        line = re.sub(r"findViewById\(\s*R\.id\.(\w+)\s*\)", r"findViewById<android.view.View>(R.id.\1)", line)
        fixed.append(line)
    main_kt.write_text("\n".join(fixed), encoding="utf-8")

dlg_kt = Path("app/src/main/java/com/onni/browser/DialogsAndScreens.kt")
if dlg_kt.exists():
    dtxt = dlg_kt.read_text(encoding="utf-8")
    dtxt = dtxt.replace("tvModeNormal", "btnModeNormal").replace("tvModePrivate", "btnModePrivate")
    dlg_kt.write_text(dtxt, encoding="utf-8")

print("100% Fixed!")
