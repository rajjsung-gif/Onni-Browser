from pathlib import Path

ICONS = {
    "app/src/main/res/drawable/bg_glass_bottom_bar.xml": """<layer-list xmlns:android="http://android.com">
    <item><shape android:shape="rectangle"><solid android:color="#88141824" /></shape></item>
    <item android:gravity="top" android:height="1dp"><shape android:shape="rectangle"><solid android:color="#33FFFFFF" /></shape></item>
</layer-list>""",
    "app/src/main/res/drawable/bg_tab_counter_badge.xml": """<shape xmlns:android="http://android.com" android:shape="rectangle">
    <corners android:radius="6dp" />
    <stroke android:width="1.8dp" android:color="#E0E6F0" />
</shape>""",
    "app/src/main/res/drawable/ic_nav_back.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#E0E6F0" android:pathData="M15.41,7.41L14,6l-6,6 6,6 1.41,-1.41L10.83,12z"/>
</vector>""",
    "app/src/main/res/drawable/ic_nav_home.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#E0E6F0" android:pathData="M10,20v-6h4v6h5v-8h3L12,3 2,12h3v8z"/>
</vector>""",
    "app/src/main/res/drawable/ic_nav_menu.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#E0E6F0" android:pathData="M3,18h18v-2L3,16v2zM3,13h18v-2L3,11v2zM3,6v2h18L21,6L3,6z"/>
    <path android:fillColor="#FF4081" android:pathData="M19,5m-3,0a3,3 0,1 1,6 0a3,3 0,1 1,-6 0"/>
</vector>""",
    "app/src/main/res/drawable/ic_nav_download.xml": """<vector xmlns:android="http://android.com" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#E0E6F0" android:pathData="M19,9h-4V3H9v6H5l7,7 7,-7zM5,18v2h14v-2H5z"/>
</vector>"""
}

for p, c in ICONS.items():
    t = Path(p)
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(c, encoding="utf-8")
print("Icons fixed!")
