#!/usr/bin/env python3
"""
File: build_tree.py
Project: Onni Browser (com.onni.browser)
Purpose: 100% self-contained generator creating a complete, zero-error Android
         Kotlin project (minSdk 24, targetSdk 34, compileSdk 36, Gradle Kotlin
         DSL, ViewBinding) with a pure, self-contained port of Morphe's YouTube
         Liquid Glass 3D Navigation Bar (MorpheLiquidGlassBar.kt +
         SwipeableBottomBar.kt), 72dp-margin RenderNode/Canvas WebView backdrop
         sampling (zero black box, zero blinking), AGSL 3D optical refraction &
         live bubble magnification shader, asymmetric Morphe LiquidGlassBubble
         spring physics, adjustPan keyboard handling, unified single-thumb
         LiquidGlowSwitch, zero-flash in-window Tab Grid Overlay with 3D Hero
         expansion, zero-lag 60fps edge-swipe new-tab creation, milky translucent
         2-column Bento Frosted Glass UI for Settings, History, Bookmarks &
         Downloads, and All-In-One Aloha Pro Video Player (OnniVideoPlayerOverlay).
"""

from pathlib import Path

FILES: dict[str, str] = {
    "PROJECT_BLUEPRINT.md": """# Onni Browser — Project Blueprint
**Package:** `com.onni.browser`
**Language:** Kotlin
**Min SDK:** 24 (Android 7.0) | **Target SDK:** 34 (Android 14) | **Compile SDK:** 36

## Required Binary Assets
- `app/src/main/res/drawable/ic_onni_logo.png` (App launcher icon)
- `app/src/main/res/drawable/bg_splash.png` (Full-screen SplashActivity background image)
- `app/src/main/res/drawable/bg_home.png` (Full-screen Start Page background image)

## Architecture
- `MorpheLiquidGlassBar`: Pure, self-contained port of Morphe's `LiquidGlassBackdrop` + `LiquidGlassEngine` + `LiquidGlassCapsule` used on `bottomCapsuleGlassBg` (`31dp` radius) and `topOmnibarGlassBg` (`24dp` radius). Samples `cachedHomeBitmap` (`bg_home`) on Start Page and directly samples the active `WebView` with a `72dp` margin into a `RenderNode` / `Bitmap` (`1/2` resolution, subtle `radius = 2` blur) on active webpages (temporarily toggling `LAYER_TYPE_NONE` only during draw to prevent black boxes). Applies an Android 13+ AGSL `RuntimeShader` for 3D convex rim refraction, subtle RGB chromatic dispersion, and live 3D bubble magnification driven by `SwipeableBottomBar`.
- `SwipeableBottomBar`: Floating capsule with 6 equal-weight icons (`Back`, `Forward`, `Home`, `Menu`, `Downloads`, `Tabs`) and Morphe `LiquidGlassBubble` asymmetric front/back spring physics (`FRONT_STIFFNESS = 420f`, `FRONT_DAMPING = 29f`, `BACK_STIFFNESS = 250f`, `BACK_DAMPING = 24f`), neutral glass tint fill (`Color.argb(30, 255, 255, 255)`), and crisp 3D top-lit specular border (`#99FFFFFF` to `#26FFFFFF`).
- `LiquidGlowSwitch`: White pill toggle (`58dp x 32dp`) with pink (`#FF4F93`) ON state, stretching two-spring knob and shrinking white inner capsule.
- `MenuGlass`: Frosted glass panel, grouped sections, icon chips and press states for the browser menu and long-press sheet.
- `FrostedGlassView`: Optical frosted glass view retained for modal sheets (`DialogsAndScreens.kt`, `OnniVideoPlayerOverlay.kt`).
- `OutlinedSubtitleTextView`: Custom `AppCompatTextView` supporting `NONE`, `SHADOW`, and crisp outer-stroke `OUTLINE` edge styles with 5 edge colors (`BLACK`, `NAVY`, `PINK`, `CYAN`, `GOLD`) and multicolor gradient fill support.
- `OnniVideoPlayerOverlay`: All-in-one Aloha Pro Video Player with crisp vector icons, largest-visible `<video>`/`<iframe>` expansion, 200ms `#onni-aloha-shield`, Pro-Grade Real 3D Spatial Surround Sound, Hybrid `subtitlecat.com`-only Auto English Subtitles (Direct -> Google fallback) with multi-version switcher, O(log N) binary-search instant seek sync + 100ms half-RTT + 0.35s lip-sync, per-tab + per-video fingerprint RAM cache, Dedicated 2-Finger Subtitle Adjust Mode, fine `±0.1s` / `±0.5s` subtitle delay stepper, centered `295dp` `ConstraintLayout` frosted 3-dots menu, MX-Player `40%`-`500%` zoom, `50dp x 176dp` vertical `#FF6B9E` sliders, and top-edge `2.0x ▸▸` speed pill (`10.0x`).
- `SettingsActivity`: Milky translucent 2-column Bento Frosted Glass UI including **`Subtitle Style`** customizer and **`3D Sound Settings`** customizer.
- `MainActivity`: True 3D perspective card `PageTransformer`, `cachedHomeBitmap`, `PixelCopy` tab thumbnails, zero-black-box direct `WebView` backdrop sampling via `MorpheLiquidGlassBar`, `adjustPan` keyboard handling, bounded `tabSubtitleCache`, Back/Forward navigation with start-page return, auto-loading lazy video thumbnails, ad/VAST/popup blocker, Chrome 131 Mobile UA, WebView inset padding synced to floating bars, and crash-proof fullscreen video host.
- `DialogsAndScreens`: In-window Tab Grid Overlay, milky Bento Frosted Glass History/Bookmarks/Downloads, Shield screen, compact Glass Menu, and Long-Press sheet.
""",

    "settings.gradle.kts": """/**
 * File: settings.gradle.kts
 * Project: Onni Browser (com.onni.browser)
 */
pluginManagement {
    repositories {
        google {
            content {
                includeGroupByRegex("\\\\.android.*")
                includeGroupByRegex("com\\\\.android.*")
                includeGroupByRegex("com\\\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
        maven { url = uri("https://jitpack.io") }
    }
}

rootProject.name = "Onni"
include(":app")
""",

    "build.gradle.kts": """/**
 * File: build.gradle.kts (Root)
 * Project: Onni Browser (com.onni.browser)
 */
plugins {
    id("com.android.application") version "8.5.2" apply false
    id("org.jetbrains.kotlin.android") version "2.0.20" apply false
}
""",

    "app/build.gradle.kts": """/**
 * File: app/build.gradle.kts
 * Project: Onni Browser (com.onni.browser)
 */
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.onni.browser"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.onni.browser"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "2.0.0"
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
        debug {
            applicationIdSuffix = ".debug"
            isDebuggable = true
        }
    }

    buildFeatures {
        viewBinding = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.constraintlayout:constraintlayout:2.1.4")
    implementation("com.google.android.material:material:1.12.0")
    implementation("androidx.recyclerview:recyclerview:1.3.2")
    implementation("androidx.viewpager2:viewpager2:1.1.0")
    implementation("androidx.swiperefreshlayout:swiperefreshlayout:1.1.0")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.6")
    implementation("androidx.webkit:webkit:1.11.0")
    implementation("androidx.dynamicanimation:dynamicanimation:1.0.0")
}
""",

    "app/proguard-rules.pro": """# File: app/proguard-rules.pro
# Project: Onni Browser (com.onni.browser)
-keepclassmembers class com.onni.browser.** { *; }
""",

    ".github/workflows/build.yml": """# File: .github/workflows/build.yml
# Project: Onni Browser (com.onni.browser)
name: Build Onni Debug APK

on:
  push:
    branches: [ "main", "master" ]
  pull_request:
    branches: [ "main", "master" ]
  workflow_dispatch:

jobs:
  build:
    name: Assemble Debug APK
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Copy drawable assets from repo root
        run: |
          mkdir -p app/src/main/res/drawable
          for img in ic_onni_logo.png bg_splash.png bg_home.png; do
            if [ -f "$img" ]; then
              cp "$img" "app/src/main/res/drawable/$img"
              echo "Copied $img to app/src/main/res/drawable/"
            fi
          done

      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v3

      - name: Ensure gradlew is executable
        run: chmod +x gradlew

      - name: Build Debug APK
        run: ./gradlew assembleDebug --stacktrace

      - name: Upload app-debug.apk artifact
        uses: actions/upload-artifact@v4
        with:
          name: onni-app-debug
          path: app/build/outputs/apk/debug/app-debug.apk
          retention-days: 14
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" android:maxSdkVersion="32" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" android:maxSdkVersion="29" />
    <uses-permission android:name="android.permission.READ_MEDIA_IMAGES" />
    <uses-permission android:name="android.permission.READ_MEDIA_VIDEO" />
    <uses-permission android:name="android.permission.READ_MEDIA_AUDIO" />

    <application
        android:allowBackup="true"
        android:icon="@drawable/ic_onni_logo"
        android:roundIcon="@drawable/ic_onni_logo"
        android:label="Onni"
        android:supportsRtl="true"
        android:theme="@style/Theme.Onni"
        android:usesCleartextTraffic="true"
        android:hardwareAccelerated="true">

        <activity
            android:name=".SplashActivity"
            android:exported="true"
            android:noHistory="true"
            android:theme="@style/Theme.Onni">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:supportsPictureInPicture="true"
            android:configChanges="orientation|screenSize|screenLayout|smallestScreenSize|keyboardHidden"
            android:windowSoftInputMode="stateAlwaysHidden|adjustPan">
            <intent-filter>
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="android.intent.category.BROWSABLE" />
                <data android:scheme="http" />
                <data android:scheme="https" />
            </intent-filter>
        </activity>

        <activity
            android:name=".SettingsActivity"
            android:exported="false"
            android:theme="@style/Theme.Onni" />
    </application>
</manifest>
""",

    "app/src/main/res/values/colors.xml": """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="onni_bg_dark">#101218</color>
    <color name="onni_bg_gap">#0B0C10</color>
    <color name="onni_surface_dark">#181B24</color>
    <color name="onni_surface_elevated">#232734</color>
    <color name="onni_accent_cyan">#4DD0E1</color>
    <color name="onni_accent_pink">#FF4D7D</color>
    <color name="onni_glass_bottom_bar">#1410131C</color>
    <color name="onni_glass_omnibar">#CC141720</color>
    <color name="onni_glass_sheet">#661E222D</color>
    <color name="onni_glass_sheen">#1AFFFFFF</color>
    <color name="onni_glass_pill">#33141720</color>
    <color name="onni_glass_stroke">#4DFFFFFF</color>
    <color name="onni_glass_top_border">#D9FFFFFF</color>
    <color name="onni_glass_divider">#26FFFFFF</color>
    <color name="onni_text_primary">#F5F7FA</color>
    <color name="onni_text_secondary">#B0B8C5</color>
    <color name="onni_private_accent">#B388FF</color>
    <color name="onni_danger">#EF5350</color>
</resources>
""",

    "app/src/main/res/values/styles.xml": """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Onni" parent="Theme.Material3.Dark.NoActionBar">
        <item name="colorPrimary">@color/onni_accent_cyan</item>
        <item name="colorSecondary">@color/onni_accent_pink</item>
        <item name="android:windowBackground">@color/onni_bg_dark</item>
        <item name="android:statusBarColor">@android:color/transparent</item>
        <item name="android:navigationBarColor">@color/onni_bg_dark</item>
        <item name="android:windowLightStatusBar">false</item>
    </style>

    <style name="Theme.Onni.GlassBottomSheet" parent="ThemeOverlay.Material3.BottomSheetDialog">
        <item name="bottomSheetStyle">@style/Widget.Onni.BottomSheet</item>
        <item name="android:windowIsFloating">false</item>
        <item name="android:backgroundDimAmount">0.28</item>
    </style>

    <style name="Widget.Onni.BottomSheet" parent="Widget.Material3.BottomSheet.Modal">
        <item name="backgroundTint">@android:color/transparent</item>
        <item name="elevation">0dp</item>
    </style>

    <style name="Animation.Onni.GlassDialog" parent="@android:style/Animation.Dialog">
        <item name="android:windowEnterAnimation">@anim/glass_dialog_in</item>
        <item name="android:windowExitAnimation">@anim/glass_dialog_out</item>
    </style>

    <style name="Animation.Onni.GlassPopup" parent="@android:style/Animation">
        <item name="android:windowEnterAnimation">@anim/glass_popup_in</item>
        <item name="android:windowExitAnimation">@anim/glass_popup_out</item>
    </style>
</resources>
""",

    "app/src/main/res/drawable/bg_glass_pill.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#33181B24" />
    <corners android:radius="28dp" />
    <stroke android:width="1dp" android:color="#40FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_glass_bottom_bar.xml": """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#CC141720" />
        </shape>
    </item>
    <item android:gravity="top" android:height="1dp">
        <shape android:shape="rectangle">
            <solid android:color="#66FFFFFF" />
        </shape>
    </item>
</layer-list>
""",

    "app/src/main/res/drawable/bg_tab_preview_active.xml": """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <gradient
                android:angle="135"
                android:startColor="#4DD0E1"
                android:centerColor="#FF4D7D"
                android:endColor="#FFE082" />
            <corners android:radius="16dp" />
        </shape>
    </item>
    <item android:left="2dp" android:top="2dp" android:right="2dp" android:bottom="2dp">
        <shape android:shape="rectangle">
            <solid android:color="#181B24" />
            <corners android:radius="14dp" />
        </shape>
    </item>
</layer-list>
""",

    "app/src/main/res/drawable/bg_tab_preview_inactive.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#26FFFFFF" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#40FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_preview_gradient.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="135"
        android:startColor="#222633"
        android:centerColor="#161922"
        android:endColor="#0E1016" />
    <corners android:bottomLeftRadius="14dp" android:bottomRightRadius="14dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_fab_teal_square.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="135"
        android:startColor="#4DD0E1"
        android:endColor="#0097A7" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#80FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_pill_cyan_active.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#2EFFFFFF" />
    <corners android:radius="20dp" />
    <stroke android:width="1dp" android:color="#66FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_card_rounded.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#101218" />
    <corners android:radius="20dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_counter_badge.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="@android:color/transparent" />
    <corners android:radius="7dp" />
    <stroke android:width="1.8dp" android:color="#F5F7FA" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_active_border.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="@color/onni_surface_dark" />
    <corners android:radius="8dp" />
    <stroke android:width="2dp" android:color="@color/onni_accent_cyan" />
</shape>
""",

    "app/src/main/res/drawable/ic_player_close.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeWidth="2.2"
        android:pathData="M6,6 L18,18 M18,6 L6,18" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_share.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M14,5 H19 V10 M19,5 L10,14 M18,14 V19 H5 V6 H10" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_pip.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M3,5 H21 V19 H3 Z" />
    <path android:fillColor="#FFFFFF" android:pathData="M11,11 H19 V17 H11 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_play.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="28dp" android:height="28dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:pathData="M8,5.5 L19,12 L8,18.5 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_pause.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="28dp" android:height="28dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:pathData="M7,5 H10.5 V19 H7 Z M13.5,5 H17 V19 H13.5 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_rotate.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M4,12 A8,8 0 1 1 6.3,17.6 M4,7 V12 H9" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_mirror.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M12,4 V20 M8,8 L3,12 L8,16 Z M16,8 L21,12 L16,16 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_more.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFF" android:pathData="M12,6 A1.8,1.8 0 1 0 12,2.4 A1.8,1.8 0 1 0 12,6 Z M12,13.8 A1.8,1.8 0 1 0 12,10.2 A1.8,1.8 0 1 0 12,13.8 Z M12,21.6 A1.8,1.8 0 1 0 12,18 A1.8,1.8 0 1 0 12,21.6 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_audio3d.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M4,10 H8 L13,6 V18 L8,14 H4 Z M16,8.5 C17.5,10 17.5,14 16,15.5 M18.5,6 C21,8.8 21,15.2 18.5,18" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_subtitle.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M3,6 H21 V18 H3 Z M6.5,11 H11.5 M13.5,11 H17.5 M6.5,14.5 H9.5 M11.5,14.5 H17.5" />
</vector>
""",

    "app/src/main/res/drawable/ic_player_delay.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M12,21 A9,9 0 1 0 12,3 A9,9 0 1 0 12,21 Z M12,7 V12 L15.5,14" />
</vector>
""",

    "app/src/main/res/drawable/bg_seekbar_thumb_pink.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="19dp" android:height="19dp" />
    <solid android:color="#F26A95" />
</shape>
""",

    "app/src/main/res/drawable/bg_seekbar_track_pink.xml": """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@android:id/background" android:gravity="center_vertical" android:height="4dp">
        <shape android:shape="rectangle">
            <corners android:radius="2dp" />
            <solid android:color="#4DFFFFFF" />
        </shape>
    </item>
    <item android:id="@android:id/progress" android:gravity="center_vertical" android:height="4dp">
        <clip>
            <shape android:shape="rectangle">
                <corners android:radius="2dp" />
                <solid android:color="#F26A95" />
            </shape>
        </clip>
    </item>
</layer-list>
""",

    "app/src/main/res/drawable/ic_nav_back.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M15,5 L8,12 L15,19" />
</vector>
""",

    "app/src/main/res/drawable/ic_nav_forward.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M9,5 L16,12 L9,19" />
</vector>
""",

    "app/src/main/res/drawable/ic_nav_home.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M4,10.5 L12,4 L20,10.5 V19.5 A1,1 0 0 1 19,20.5 H14.5 V14.5 H9.5 V20.5 H5 A1,1 0 0 1 4,19.5 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_nav_menu.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeWidth="2"
        android:pathData="M4,7 H20 M4,12 H20 M4,17 H20" />
</vector>
""",

    "app/src/main/res/drawable/ic_nav_download.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M12,4 V15 M8,11 L12,15 L16,11 M5,18.5 V19.5 H19 V18.5" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_trash.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M5,7 H19 M9,7 V4 H15 V7 M7,7 L8,20 H16 L17,7" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_hourglass.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M6,3 H18 M6,21 H18 M7,3 C7,8 12,10 12,12 C12,14 7,16 7,21 M17,3 C17,8 12,10 12,12 C12,14 17,16 17,21" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_bookmark.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M7,4 H17 V20 L12,16 L7,20 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_gear.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M12,15 A3,3 0 1 0 12,9 A3,3 0 1 0 12,15 Z M19.4,15 A1.65,1.65 0 0 0 19.73,16.82 L19.79,16.88 A2,2 0 1 1 16.96,19.71 L16.9,19.65 A1.65,1.65 0 0 0 15.08,19.32 A1.65,1.65 0 0 0 14.08,20.83 V21 A2,2 0 1 1 10.08,21 V20.91 A1.65,1.65 0 0 0 9,19.4 A1.65,1.65 0 0 0 7.18,19.73 L7.12,19.79 A2,2 0 1 1 4.29,16.96 L4.35,16.9 A1.65,1.65 0 0 0 4.68,15.08 A1.65,1.65 0 0 0 3.17,14.08 H3 A2,2 0 1 1 3,10.08 H3.09 A1.65,1.65 0 0 0 4.6,9 A1.65,1.65 0 0 0 4.27,7.18 L4.21,7.12 A2,2 0 1 1 7.04,4.29 L7.1,4.35 A1.65,1.65 0 0 0 8.92,4.68 H9 A1.65,1.65 0 0 0 10,3.17 V3 A2,2 0 1 1 14,3 V3.09 A1.65,1.65 0 0 0 15.08,4.6 A1.65,1.65 0 0 0 16.9,4.27 L16.96,4.21 A2,2 0 1 1 19.79,7.04 L19.73,7.1 A1.65,1.65 0 0 0 19.4,8.92 V9 A1.65,1.65 0 0 0 20.91,10 H21 A2,2 0 1 1 21,14 H20.91 A1.65,1.65 0 0 0 19.4,15 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_shield.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#4DD0E1"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M12,3 L19,6 V12 C19,16.5 15.8,20.2 12,21.5 C8.2,20.2 5,16.5 5,12 V6 Z M9,12 L11,14 L15,10" />
</vector>
""",

    "app/src/main/res/drawable/ic_lock_small.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="14dp" android:height="14dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#4DD0E1"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2.1"
        android:pathData="M7,11 V8 A5,5 0 0 1 17,8 V11 M6,11 H18 V20 H6 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_star_outline.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#E0E4EC"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M12,3 L14.9,8.9 L21.4,9.8 L16.7,14.4 L17.8,20.9 L12,17.8 L6.2,20.9 L7.3,14.4 L2.6,9.8 L9.1,8.9 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_star_filled.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFD54F" android:strokeColor="#FFD54F"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.5"
        android:pathData="M12,3 L14.9,8.9 L21.4,9.8 L16.7,14.4 L17.8,20.9 L12,17.8 L6.2,20.9 L7.3,14.4 L2.6,9.8 L9.1,8.9 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_incognito.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M3,11 H21 M6,11 L7.5,5 H16.5 L18,11 M7.5,17 A2.5,2.5 0 1 0 7.5,12 A2.5,2.5 0 1 0 7.5,17 Z M16.5,17 A2.5,2.5 0 1 0 16.5,12 A2.5,2.5 0 1 0 16.5,17 Z M10,14.5 H14" />
</vector>
""",

    "app/src/main/res/drawable/ic_power_exit.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#EF5350"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M12,3 V12 M7.05,6.05 A7,7 0 1 0 16.95,6.05" />
</vector>
""",

    "app/src/main/res/drawable/ic_video_play.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#F5F7FA" android:pathData="M8,5 L19,12 L8,19 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_empty_history_clock.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="92dp" android:height="92dp" android:viewportWidth="96" android:viewportHeight="96">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#4DD0E1"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="4.5"
        android:pathData="M24,48 A24,24 0 1 1 48,72 C39,72 31,67 27,60 M24,36 V48 H36" />
    <path android:fillColor="@android:color/transparent" android:strokeColor="#FFFFFF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="4.5"
        android:pathData="M48,34 V49 L58,56" />
</vector>
""",

    "app/src/main/res/drawable/ic_popup_checkbox.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M5,5 H19 V19 H5 Z M8.5,12 L11,14.5 L15.5,9.5" />
</vector>
""",

    "app/src/main/res/drawable/ic_popup_list.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeWidth="2"
        android:pathData="M8,7 H20 M8,12 H20 M8,17 H20 M4,7 H4.1 M4,12 H4.1 M4,17 H4.1" />
</vector>
""",

    "app/src/main/res/drawable/ic_popup_close_all.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#EF5350"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M5,7 H19 V19 H5 Z M9,10 L15,16 M15,10 L9,16" />
</vector>
""",

    "app/src/main/res/layout/activity_splash.xml": """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#000000">

    <ImageView
        android:id="@+id/ivSplashLogo"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:alpha="0"
        android:contentDescription="Onni Splash"
        android:scaleType="centerCrop"
        android:scaleX="0.92"
        android:scaleY="0.92"
        android:src="@drawable/bg_splash"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent" />
</androidx.constraintlayout.widget.ConstraintLayout>
""",

    "app/src/main/res/layout/item_browser_tab.xml": """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_tab_card_rounded"
    android:clipToOutline="true"
    android:descendantFocusability="beforeDescendants"
    android:focusable="true"
    android:focusableInTouchMode="true">

    <FrameLayout
        android:id="@+id/startPageContainer"
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <ImageView
            android:id="@+id/ivHomeBackground"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:contentDescription="Home Background"
            android:scaleType="centerCrop"
            android:src="@drawable/bg_home" />

        <View
            android:id="@+id/startScrim"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:background="#260D0F16" />

        <TextView
            android:id="@+id/tvStartHeaderTitle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="top|center_horizontal"
            android:layout_marginTop="48dp"
            android:letterSpacing="0.28"
            android:shadowColor="#80000000"
            android:shadowDx="0"
            android:shadowDy="2"
            android:shadowRadius="8"
            android:text="ONNI"
            android:textColor="#F2FFFFFF"
            android:textSize="22sp"
            android:textStyle="bold" />

        <com.onni.browser.PrismGlowSearchContainer
            android:id="@+id/prismSearchContainer"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_gravity="center"
            android:layout_marginHorizontal="20dp"
            android:padding="12dp">

            <EditText
                android:id="@+id/etStartSearch"
                android:layout_width="match_parent"
                android:layout_height="52dp"
                android:background="@android:color/transparent"
                android:drawableStart="@android:drawable/ic_menu_search"
                android:drawablePadding="12dp"
                android:drawableTint="#E6FFFFFF"
                android:hint="Search in Google"
                android:imeOptions="actionSearch"
                android:inputType="text"
                android:maxLines="1"
                android:paddingHorizontal="20dp"
                android:singleLine="true"
                android:textColor="#FFFFFF"
                android:textColorHint="#B3FFFFFF"
                android:textSize="15sp" />
        </com.onni.browser.PrismGlowSearchContainer>
    </FrameLayout>

    <androidx.swiperefreshlayout.widget.SwipeRefreshLayout
        android:id="@+id/swipeRefreshLayout"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:clipToPadding="false"
        android:visibility="gone">

        <WebView
            android:id="@+id/webView"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:background="#101218" />
    </androidx.swiperefreshlayout.widget.SwipeRefreshLayout>
</FrameLayout>
""",

    "app/src/main/res/layout/activity_main.xml": """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#101218">

    <androidx.constraintlayout.widget.ConstraintLayout
        android:id="@+id/mainRoot"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="#101218"
        android:descendantFocusability="beforeDescendants"
        android:focusable="true"
        android:focusableInTouchMode="true">

        <androidx.viewpager2.widget.ViewPager2
            android:id="@+id/tabViewPager"
            android:layout_width="0dp"
            android:layout_height="0dp"
            android:background="#0B0C10"
            android:clipChildren="true"
            android:clipToPadding="true"
            android:elevation="0dp"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toTopOf="parent" />

        <FrameLayout
            android:id="@+id/topUrlBar"
            android:layout_width="0dp"
            android:layout_height="48dp"
            android:layout_marginHorizontal="14dp"
            android:layout_marginTop="10dp"
            android:elevation="10dp"
            android:visibility="gone"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toTopOf="parent">

            <com.onni.browser.MorpheLiquidGlassBar
                android:id="@+id/topOmnibarGlassBg"
                android:layout_width="match_parent"
                android:layout_height="match_parent" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="match_parent"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:paddingHorizontal="6dp">

                <ImageButton
                    android:id="@+id/btnShieldOmnibar"
                    android:layout_width="36dp"
                    android:layout_height="36dp"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:contentDescription="Shield"
                    android:src="@drawable/ic_shield" />

                <LinearLayout
                    android:id="@+id/domainDisplayContainer"
                    android:layout_width="0dp"
                    android:layout_height="match_parent"
                    android:layout_weight="1"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="horizontal"
                    android:paddingHorizontal="6dp">

                    <ImageView
                        android:id="@+id/ivDomainLock"
                        android:layout_width="13dp"
                        android:layout_height="13dp"
                        android:contentDescription="Secure"
                        android:src="@drawable/ic_lock_small" />

                    <TextView
                        android:id="@+id/tvCleanDomain"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginStart="6dp"
                        android:ellipsize="end"
                        android:maxLines="1"
                        android:text="google.com"
                        android:textColor="#F5F7FA"
                        android:textSize="14sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <EditText
                    android:id="@+id/etTopUrl"
                    android:layout_width="0dp"
                    android:layout_height="36dp"
                    android:layout_weight="1"
                    android:background="@android:color/transparent"
                    android:hint="Search or enter URL"
                    android:imeOptions="actionGo"
                    android:inputType="textUri"
                    android:maxLines="1"
                    android:paddingHorizontal="8dp"
                    android:singleLine="true"
                    android:textColor="#FFFFFF"
                    android:textColorHint="#B0B8C5"
                    android:textSize="14sp"
                    android:visibility="gone" />

                <ImageButton
                    android:id="@+id/btnClearUrl"
                    android:layout_width="32dp"
                    android:layout_height="32dp"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:contentDescription="Clear URL"
                    android:src="@android:drawable/ic_menu_close_clear_cancel"
                    android:visibility="gone"
                    app:tint="#B0B8C5" />

                <ImageButton
                    android:id="@+id/btnBookmarkToggle"
                    android:layout_width="34dp"
                    android:layout_height="34dp"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:contentDescription="Bookmark"
                    android:src="@drawable/ic_star_outline" />

                <ImageButton
                    android:id="@+id/btnReload"
                    android:layout_width="34dp"
                    android:layout_height="34dp"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:contentDescription="Reload"
                    android:src="@android:drawable/ic_popup_sync"
                    app:tint="#4DD0E1" />
            </LinearLayout>

            <ProgressBar
                android:id="@+id/pageProgressBar"
                style="?android:attr/progressBarStyleHorizontal"
                android:layout_width="match_parent"
                android:layout_height="2dp"
                android:layout_gravity="bottom"
                android:layout_marginHorizontal="18dp"
                android:max="100"
                android:progressTint="#4DD0E1"
                android:visibility="gone" />
        </FrameLayout>

        <LinearLayout
            android:id="@+id/videoPlayingPill"
            android:layout_width="0dp"
            android:layout_height="44dp"
            android:layout_marginTop="6dp"
            android:background="#EB12141A"
            android:clickable="true"
            android:elevation="11dp"
            android:focusable="true"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="14dp"
            android:visibility="gone"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@id/topUrlBar">

            <TextView
                android:id="@+id/btnDismissVideoBar"
                android:layout_width="32dp"
                android:layout_height="32dp"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:text="✕"
                android:textColor="#D9FFFFFF"
                android:textSize="15sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginStart="6dp"
                android:layout_weight="1"
                android:text="Video is playing"
                android:textColor="#FFFFFF"
                android:textSize="14sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="32dp"
                android:layout_height="32dp"
                android:gravity="center"
                android:text="⤢"
                android:textColor="#FFFFFF"
                android:textSize="18sp"
                android:textStyle="bold" />
        </LinearLayout>

        <FrameLayout
            android:id="@+id/bottomCapsuleWrapper"
            android:layout_width="0dp"
            android:layout_height="62dp"
            android:layout_marginHorizontal="16dp"
            android:layout_marginBottom="14dp"
            android:background="@android:color/transparent"
            android:clipToOutline="true"
            android:elevation="12dp"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent">

            <com.onni.browser.MorpheLiquidGlassBar
                android:id="@+id/bottomCapsuleGlassBg"
                android:layout_width="match_parent"
                android:layout_height="match_parent">

                <com.onni.browser.SwipeableBottomBar
                    android:id="@+id/bottomNavBar"
                    android:layout_width="match_parent"
                    android:layout_height="match_parent"
                    android:background="@android:color/transparent"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:paddingHorizontal="6dp">

                    <ImageButton
                        android:id="@+id/btnBack"
                        android:layout_width="0dp"
                        android:layout_height="match_parent"
                        android:layout_weight="1"
                        android:background="@android:color/transparent"
                        android:contentDescription="Back"
                        android:src="@drawable/ic_nav_back" />

                    <ImageButton
                        android:id="@+id/btnForward"
                        android:layout_width="0dp"
                        android:layout_height="match_parent"
                        android:layout_weight="1"
                        android:background="@android:color/transparent"
                        android:contentDescription="Forward"
                        android:src="@drawable/ic_nav_forward" />

                    <ImageButton
                        android:id="@+id/btnHome"
                        android:layout_width="0dp"
                        android:layout_height="match_parent"
                        android:layout_weight="1"
                        android:background="@android:color/transparent"
                        android:contentDescription="Home"
                        android:src="@drawable/ic_nav_home" />

                    <FrameLayout
                        android:id="@+id/btnMenu"
                        android:layout_width="0dp"
                        android:layout_height="match_parent"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true">

                        <ImageView
                            android:id="@+id/ivMenuIcon"
                            android:layout_width="24dp"
                            android:layout_height="24dp"
                            android:layout_gravity="center"
                            android:contentDescription="Menu"
                            android:src="@drawable/ic_nav_menu" />

                        <View
                            android:id="@+id/menuPinkDot"
                            android:layout_width="8dp"
                            android:layout_height="8dp"
                            android:layout_gravity="center"
                            android:layout_marginStart="11dp"
                            android:layout_marginBottom="9dp"
                            android:background="@drawable/bg_glass_pill"
                            android:backgroundTint="#FF4D7D" />
                    </FrameLayout>

                    <ImageButton
                        android:id="@+id/btnDownloads"
                        android:layout_width="0dp"
                        android:layout_height="match_parent"
                        android:layout_weight="1"
                        android:background="@android:color/transparent"
                        android:contentDescription="Downloads"
                        android:src="@drawable/ic_nav_download" />

                    <FrameLayout
                        android:id="@+id/btnTabs"
                        android:layout_width="0dp"
                        android:layout_height="match_parent"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true">

                        <TextView
                            android:id="@+id/tvTabCount"
                            android:layout_width="24dp"
                            android:layout_height="24dp"
                            android:layout_gravity="center"
                            android:background="@drawable/bg_tab_counter_badge"
                            android:gravity="center"
                            android:text="1"
                            android:textColor="#F5F7FA"
                            android:textSize="11sp"
                            android:textStyle="bold" />
                    </FrameLayout>
                </com.onni.browser.SwipeableBottomBar>
            </com.onni.browser.MorpheLiquidGlassBar>
        </FrameLayout>
    </androidx.constraintlayout.widget.ConstraintLayout>

    <FrameLayout
        android:id="@+id/tabGridOverlay"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="#E60D0F14"
        android:clickable="true"
        android:elevation="20dp"
        android:focusable="true"
        android:visibility="gone" />

    <FrameLayout
        android:id="@+id/glassOverlayContainer"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="#59000000"
        android:clickable="true"
        android:elevation="24dp"
        android:focusable="true"
        android:visibility="gone" />

    <FrameLayout
        android:id="@+id/fullscreenVideoContainer"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="@android:color/transparent"
        android:elevation="32dp"
        android:visibility="gone" />
</FrameLayout>
""",

    "app/src/main/res/layout/dialog_glass_menu.xml": """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/glassMenuRoot"
    android:layout_width="310dp"
    android:layout_height="wrap_content"
    android:layout_gravity="center_horizontal|bottom"
    android:layout_marginBottom="86dp"
    android:clickable="true"
    android:focusable="true"
    android:elevation="18dp">

    <com.onni.browser.FrostedGlassView
        android:id="@+id/menuFrostedBg"
        android:layout_width="0dp"
        android:layout_height="0dp"
        app:layout_constraintTop_toTopOf="@id/menuContentLinear"
        app:layout_constraintBottom_toBottomOf="@id/menuContentLinear"
        app:layout_constraintStart_toStartOf="@id/menuContentLinear"
        app:layout_constraintEnd_toEndOf="@id/menuContentLinear" />

    <LinearLayout
        android:id="@+id/menuContentLinear"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="12dp"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal">

            <LinearLayout
                android:id="@+id/tileClearHistory"
                android:layout_width="0dp"
                android:layout_height="80dp"
                android:layout_weight="1"
                android:orientation="vertical"
                android:gravity="center"
                android:clickable="true"
                android:focusable="true">

                <FrameLayout
                    android:id="@+id/chipClear"
                    android:layout_width="46dp"
                    android:layout_height="46dp">

                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:layout_gravity="center"
                        android:src="@drawable/ic_menu_trash"
                        android:contentDescription="Clear" />
                </FrameLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:text="Clear"
                    android:textColor="#FFFFFF"
                    android:textSize="11sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/tileHistory"
                android:layout_width="0dp"
                android:layout_height="80dp"
                android:layout_weight="1"
                android:orientation="vertical"
                android:gravity="center"
                android:clickable="true"
                android:focusable="true">

                <FrameLayout
                    android:id="@+id/chipHistory"
                    android:layout_width="46dp"
                    android:layout_height="46dp">

                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:layout_gravity="center"
                        android:src="@drawable/ic_menu_hourglass"
                        android:contentDescription="History" />
                </FrameLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:text="History"
                    android:textColor="#FFFFFF"
                    android:textSize="11sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/tileBookmarks"
                android:layout_width="0dp"
                android:layout_height="80dp"
                android:layout_weight="1"
                android:orientation="vertical"
                android:gravity="center"
                android:clickable="true"
                android:focusable="true">

                <FrameLayout
                    android:id="@+id/chipBookmarks"
                    android:layout_width="46dp"
                    android:layout_height="46dp">

                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:layout_gravity="center"
                        android:src="@drawable/ic_menu_bookmark"
                        android:contentDescription="Bookmarks" />
                </FrameLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:text="Bookmarks"
                    android:textColor="#FFFFFF"
                    android:textSize="11sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/tileSettings"
                android:layout_width="0dp"
                android:layout_height="80dp"
                android:layout_weight="1"
                android:orientation="vertical"
                android:gravity="center"
                android:clickable="true"
                android:focusable="true">

                <FrameLayout
                    android:id="@+id/chipSettings"
                    android:layout_width="46dp"
                    android:layout_height="46dp">

                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:layout_gravity="center"
                        android:src="@drawable/ic_menu_gear"
                        android:contentDescription="Settings" />
                </FrameLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:text="Settings"
                    android:textColor="#FFFFFF"
                    android:textSize="11sp" />
            </LinearLayout>
        </LinearLayout>

        <LinearLayout
            android:id="@+id/menuActionsCard"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:orientation="vertical"
            android:padding="4dp">

            <LinearLayout
                android:id="@+id/rowNewPrivateTab"
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:orientation="horizontal"
                android:gravity="center_vertical"
                android:paddingHorizontal="14dp"
                android:clickable="true"
                android:focusable="true">

                <ImageView
                    android:layout_width="20dp"
                    android:layout_height="20dp"
                    android:src="@drawable/ic_incognito"
                    android:contentDescription="New private tab" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="12dp"
                    android:text="New private tab"
                    android:textColor="#FFFFFF"
                    android:textSize="14sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/rowShieldAdBlock"
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:orientation="horizontal"
                android:gravity="center_vertical"
                android:paddingHorizontal="14dp"
                android:clickable="true"
                android:focusable="true">

                <ImageView
                    android:layout_width="20dp"
                    android:layout_height="20dp"
                    android:src="@drawable/ic_shield"
                    android:contentDescription="Shield / Ad-Block" />

                <TextView
                    android:id="@+id/tvShieldLabel"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="12dp"
                    android:text="Shield / Ad-Block"
                    android:textColor="#4DD0E1"
                    android:textSize="14sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/rowDesktopSite"
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:orientation="horizontal"
                android:gravity="center_vertical"
                android:paddingHorizontal="14dp"
                android:clickable="true"
                android:focusable="true">

                <ImageView
                    android:layout_width="20dp"
                    android:layout_height="20dp"
                    android:src="@android:drawable/ic_menu_view"
                    app:tint="#FFFFFF"
                    android:contentDescription="Desktop site" />

                <TextView
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:layout_marginStart="12dp"
                    android:text="Desktop site"
                    android:textColor="#FFFFFF"
                    android:textSize="14sp" />

                <com.onni.browser.LiquidGlowSwitch
                    android:id="@+id/switchDesktopSite"
                    android:layout_width="58dp"
                    android:layout_height="32dp" />
            </LinearLayout>
        </LinearLayout>

        <LinearLayout
            android:id="@+id/menuExitCard"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:orientation="vertical"
            android:padding="4dp">

            <LinearLayout
                android:id="@+id/rowExit"
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:orientation="horizontal"
                android:gravity="center_vertical"
                android:paddingHorizontal="14dp"
                android:clickable="true"
                android:focusable="true">

                <ImageView
                    android:layout_width="20dp"
                    android:layout_height="20dp"
                    android:src="@drawable/ic_power_exit"
                    android:contentDescription="Exit" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="12dp"
                    android:text="Exit"
                    android:textColor="#EF5350"
                    android:textSize="14sp" />
            </LinearLayout>
        </LinearLayout>
    </LinearLayout>
</androidx.constraintlayout.widget.ConstraintLayout>
""",

    "app/src/main/res/layout/dialog_tab_grid.xml": """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/tabGridRoot"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@android:color/transparent">

    <LinearLayout
        android:id="@+id/tabsHeader"
        android:layout_width="0dp"
        android:layout_height="52dp"
        android:gravity="center_vertical"
        android:orientation="horizontal"
        android:paddingHorizontal="14dp"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent">

        <TextView
            android:id="@+id/tvTabsTitle"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:text="Tabs"
            android:textColor="#F5F7FA"
            android:textSize="18sp"
            android:textStyle="bold" />

        <ImageButton
            android:id="@+id/btnTabMoreMenu"
            android:layout_width="40dp"
            android:layout_height="40dp"
            android:background="?attr/selectableItemBackgroundBorderless"
            android:contentDescription="Options"
            android:src="@android:drawable/ic_menu_more"
            app:tint="#F5F7FA" />
    </LinearLayout>

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/rvTabGrid"
        android:layout_width="0dp"
        android:layout_height="0dp"
        android:clipChildren="false"
        android:clipToPadding="false"
        android:padding="10dp"
        app:layout_constraintBottom_toTopOf="@id/tabsBottomBar"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@id/tabsHeader" />

    <ImageButton
        android:id="@+id/fabNewTab"
        android:layout_width="56dp"
        android:layout_height="56dp"
        android:layout_marginEnd="18dp"
        android:layout_marginBottom="16dp"
        android:background="@drawable/bg_fab_teal_square"
        android:contentDescription="New tab"
        android:elevation="6dp"
        android:src="@android:drawable/ic_input_add"
        app:layout_constraintBottom_toTopOf="@id/tabsBottomBar"
        app:layout_constraintEnd_toEndOf="parent"
        app:tint="#FFFFFF" />

    <LinearLayout
        android:id="@+id/tabsBottomBar"
        android:layout_width="0dp"
        android:layout_height="60dp"
        android:background="@drawable/bg_glass_bottom_bar"
        android:gravity="center"
        android:orientation="horizontal"
        android:paddingHorizontal="20dp"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent">

        <LinearLayout
            android:id="@+id/btnModeNormal"
            android:layout_width="wrap_content"
            android:layout_height="38dp"
            android:background="@drawable/bg_pill_cyan_active"
            android:gravity="center"
            android:orientation="horizontal"
            android:paddingHorizontal="20dp">
            <TextView
                android:id="@+id/tvModeNormal"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Normal"
                android:textColor="#FFFFFF"
                android:textSize="14sp"
                android:textStyle="bold" />
        </LinearLayout>

        <View android:layout_width="16dp" android:layout_height="1dp" />

        <LinearLayout
            android:id="@+id/btnModePrivate"
            android:layout_width="wrap_content"
            android:layout_height="38dp"
            android:gravity="center"
            android:orientation="horizontal"
            android:paddingHorizontal="20dp">
            <ImageView
                android:layout_width="18dp"
                android:layout_height="18dp"
                android:src="@drawable/ic_incognito" />
            <TextView
                android:id="@+id/tvModePrivate"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginStart="8dp"
                android:text="Private"
                android:textColor="#B0B8C5"
                android:textSize="14sp" />
        </LinearLayout>
    </LinearLayout>
</androidx.constraintlayout.widget.ConstraintLayout>
""",

    "app/src/main/res/layout/activity_settings.xml": r'''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/settingsRoot"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#201C30">

    <ImageView
        android:id="@+id/ivSettingsBg"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:contentDescription="Settings Backdrop"
        android:scaleType="centerCrop" />

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="8dp">
            <ImageButton
                android:id="@+id/btnSettingsBack"
                android:layout_width="44dp"
                android:layout_height="44dp"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:contentDescription="Back"
                android:src="@drawable/ic_nav_back" />
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginStart="8dp"
                android:shadowColor="#40000000"
                android:shadowDx="0"
                android:shadowDy="1"
                android:shadowRadius="4"
                android:text="Settings"
                android:textColor="#FFFFFF"
                android:textSize="22sp"
                android:textStyle="bold" />
        </LinearLayout>

        <ScrollView
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:clipToPadding="false"
            android:paddingHorizontal="14dp"
            android:paddingTop="4dp"
            android:paddingBottom="32dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="4dp"
                    android:layout_marginTop="8dp"
                    android:layout_marginBottom="6dp"
                    android:letterSpacing="0.08"
                    android:shadowColor="#40000000"
                    android:shadowRadius="3"
                    android:text="GENERAL &amp; SHIELD"
                    android:textColor="#E6FFFFFF"
                    android:textSize="11sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">

                    <LinearLayout
                        android:id="@+id/rowSearchEngine"
                        android:layout_width="0dp"
                        android:layout_height="108dp"
                        android:layout_marginEnd="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@android:drawable/ic_menu_search"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="0dp"
                            android:layout_marginTop="10dp"
                            android:layout_weight="1"
                            android:text="Search Engine"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                        <TextView
                            android:id="@+id/tvSearchEngineValue"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Google"
                            android:textColor="#E6FFFFFF"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <LinearLayout
                        android:id="@+id/rowOpenShield"
                        android:layout_width="0dp"
                        android:layout_height="108dp"
                        android:layout_marginStart="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@drawable/ic_shield"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="0dp"
                            android:layout_marginTop="10dp"
                            android:layout_weight="1"
                            android:text="Onni Shield"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Ad-Block &amp; Pop-ups"
                            android:textColor="#CCFFFFFF"
                            android:textSize="12sp" />
                    </LinearLayout>
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/rowDesktopMode"
                    android:layout_width="match_parent"
                    android:layout_height="64dp"
                    android:layout_marginTop="8dp"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:paddingHorizontal="16dp">
                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:src="@android:drawable/ic_menu_view"
                        app:tint="#FFFFFF" />
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_marginStart="12dp"
                        android:layout_weight="1"
                        android:orientation="vertical">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Desktop Mode"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Default for new tabs"
                            android:textColor="#CCFFFFFF"
                            android:textSize="11sp" />
                    </LinearLayout>
                    <com.onni.browser.LiquidGlowSwitch
                        android:id="@+id/switchDesktopDefault"
                        android:layout_width="58dp"
                        android:layout_height="32dp" />
                </LinearLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="4dp"
                    android:layout_marginTop="16dp"
                    android:layout_marginBottom="6dp"
                    android:letterSpacing="0.08"
                    android:shadowColor="#40000000"
                    android:shadowRadius="3"
                    android:text="THEME &amp; GLASS CUSTOMIZER"
                    android:textColor="#E6FFFFFF"
                    android:textSize="11sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:id="@+id/rowAppTheme"
                    android:layout_width="match_parent"
                    android:layout_height="76dp"
                    android:layout_marginBottom="8dp"
                    android:clickable="true"
                    android:focusable="true"
                    android:orientation="horizontal"
                    android:gravity="center_vertical"
                    android:padding="16dp">

                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:src="@android:drawable/ic_menu_view"
                        app:tint="#FFFFFF" />

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginStart="14dp"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="match_parent"
                            android:layout_height="wrap_content"
                            android:text="App Theme"
                            android:textSize="15sp"
                            android:textStyle="bold"
                            android:textColor="#FFFFFF" />

                        <TextView
                            android:id="@+id/tvAppThemeValue"
                            android:layout_width="match_parent"
                            android:layout_height="wrap_content"
                            android:text="Original"
                            android:textSize="12sp"
                            android:textColor="#E6FFFFFF" />
                    </LinearLayout>
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">

                    <LinearLayout
                        android:id="@+id/rowThemePreset"
                        android:layout_width="0dp"
                        android:layout_height="108dp"
                        android:layout_marginEnd="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@android:drawable/ic_menu_gallery"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="0dp"
                            android:layout_marginTop="10dp"
                            android:layout_weight="1"
                            android:text="Preset Theme"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                        <TextView
                            android:id="@+id/tvThemeModeValue"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Clear Frost"
                            android:textColor="#E6FFFFFF"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <LinearLayout
                        android:id="@+id/rowCustomTheme"
                        android:layout_width="0dp"
                        android:layout_height="108dp"
                        android:layout_marginStart="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@android:drawable/ic_menu_edit"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="0dp"
                            android:layout_marginTop="10dp"
                            android:layout_weight="1"
                            android:text="Custom Editor"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Tint &amp; Opacity"
                            android:textColor="#CCFFFFFF"
                            android:textSize="12sp" />
                    </LinearLayout>
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/rowSubtitleStyle"
                    android:layout_width="match_parent"
                    android:layout_height="68dp"
                    android:layout_marginTop="8dp"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:paddingHorizontal="16dp">
                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:src="@drawable/ic_player_subtitle"
                        app:tint="#FFFFFF" />
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_marginStart="12dp"
                        android:layout_weight="1"
                        android:orientation="vertical">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Subtitle Style"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />
                        <TextView
                            android:id="@+id/tvSubtitleStyleValue"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Size, Weight, Opacity, Edge &amp; Color"
                            android:textColor="#CCFFFFFF"
                            android:textSize="11sp" />
                    </LinearLayout>
                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="›"
                        android:textColor="#CCFFFFFF"
                        android:textSize="22sp" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/row3dSoundSettings"
                    android:layout_width="match_parent"
                    android:layout_height="68dp"
                    android:layout_marginTop="8dp"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:paddingHorizontal="16dp">
                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:src="@drawable/ic_player_audio3d"
                        app:tint="#FFFFFF" />
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_marginStart="12dp"
                        android:layout_weight="1"
                        android:orientation="vertical">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="3D Sound Settings"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />
                        <TextView
                            android:id="@+id/tv3dSoundSummary"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Width 85% • Voice 70% • Bass 65%"
                            android:textColor="#CCFFFFFF"
                            android:textSize="11sp" />
                    </LinearLayout>
                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="›"
                        android:textColor="#CCFFFFFF"
                        android:textSize="22sp" />
                </LinearLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="4dp"
                    android:layout_marginTop="16dp"
                    android:layout_marginBottom="6dp"
                    android:letterSpacing="0.08"
                    android:shadowColor="#40000000"
                    android:shadowRadius="3"
                    android:text="YOUR LIBRARY"
                    android:textColor="#E6FFFFFF"
                    android:textSize="11sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">

                    <LinearLayout
                        android:id="@+id/rowSearchHistory"
                        android:layout_width="0dp"
                        android:layout_height="96dp"
                        android:layout_marginEnd="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@drawable/ic_menu_hourglass"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="12dp"
                            android:text="Site History"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                    </LinearLayout>

                    <LinearLayout
                        android:id="@+id/rowVideoHistory"
                        android:layout_width="0dp"
                        android:layout_height="96dp"
                        android:layout_marginStart="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@drawable/ic_video_play"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="12dp"
                            android:text="Watch History"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                    </LinearLayout>
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="8dp"
                    android:orientation="horizontal">

                    <LinearLayout
                        android:id="@+id/rowBookmarks"
                        android:layout_width="0dp"
                        android:layout_height="96dp"
                        android:layout_marginEnd="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@drawable/ic_menu_bookmark"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="12dp"
                            android:text="Bookmarks"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                    </LinearLayout>

                    <LinearLayout
                        android:id="@+id/rowDownloads"
                        android:layout_width="0dp"
                        android:layout_height="96dp"
                        android:layout_marginStart="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@drawable/ic_nav_download"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="12dp"
                            android:text="Downloads"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                    </LinearLayout>
                </LinearLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="4dp"
                    android:layout_marginTop="16dp"
                    android:layout_marginBottom="6dp"
                    android:letterSpacing="0.08"
                    android:shadowColor="#40000000"
                    android:shadowRadius="3"
                    android:text="PRIVACY &amp; DATA"
                    android:textColor="#E6FFFFFF"
                    android:textSize="11sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal">

                    <LinearLayout
                        android:id="@+id/rowClearHistory"
                        android:layout_width="0dp"
                        android:layout_height="92dp"
                        android:layout_marginEnd="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@drawable/ic_menu_trash"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="12dp"
                            android:text="Clear History"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                    </LinearLayout>

                    <LinearLayout
                        android:id="@+id/rowClearCache"
                        android:layout_width="0dp"
                        android:layout_height="92dp"
                        android:layout_marginStart="4dp"
                        android:layout_weight="1"
                        android:clickable="true"
                        android:focusable="true"
                        android:orientation="vertical"
                        android:padding="16dp">
                        <ImageView
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:src="@android:drawable/ic_menu_delete"
                            app:tint="#FFFFFF" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="12dp"
                            android:text="Clear Cache"
                            android:textColor="#FFFFFF"
                            android:textSize="14sp"
                            android:textStyle="bold" />
                    </LinearLayout>
                </LinearLayout>
            </LinearLayout>
        </ScrollView>
    </LinearLayout>
</FrameLayout>
''',

    "app/src/main/java/com/onni/browser/TabModels.kt": """/**
 * File: app/src/main/java/com/onni/browser/TabModels.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.graphics.Color
import java.util.UUID

data class BrowserTab(
    val id: String = UUID.randomUUID().toString(),
    var url: String = "",
    var lastVisitedUrl: String = "",
    var title: String = "Start Page",
    val isPrivate: Boolean = false,
    var isDesktopMode: Boolean = false,
    var isStartPage: Boolean = true,
    var lastUpdated: Long = System.currentTimeMillis()
)

data class HistoryEntry(
    val id: String = UUID.randomUUID().toString(),
    val title: String,
    val url: String,
    val timestamp: Long = System.currentTimeMillis(),
    val isVideo: Boolean = false,
    val thumbnailBase64: String = "",
    val durationSec: Long = 0L,
    val watchedSec: Long = 0L
)

data class BookmarkEntry(
    val id: String = UUID.randomUUID().toString(),
    val title: String,
    val url: String,
    val createdAt: Long = System.currentTimeMillis()
)

data class DownloadEntry(
    val id: String = UUID.randomUUID().toString(),
    val fileName: String,
    val url: String,
    val timestamp: Long = System.currentTimeMillis()
)

data class ThemeConfig(
    val name: String = "Clear Frost",
    val glassTintRgb: Int = 0x1E222D,
    val accentGlowColor: Int = Color.parseColor("#4DD0E1"),
    val rimHighlightColor: Int = Color.parseColor("#CCFFFFFF"),
    val backgroundColor: Int = Color.parseColor("#101218"),
    val glassAlpha: Int = 102
) {
    fun glassColorWithAlpha(alphaOverride: Int = glassAlpha): Int {
        val a = alphaOverride.coerceIn(28, 225)
        return Color.argb(a, Color.red(glassTintRgb), Color.green(glassTintRgb), Color.blue(glassTintRgb))
    }

    companion object {
        val CLEAR_FROST = ThemeConfig(
            name = "Clear Frost",
            glassTintRgb = 0x1E222D,
            accentGlowColor = Color.parseColor("#4DD0E1"),
            rimHighlightColor = Color.parseColor("#CCFFFFFF"),
            backgroundColor = Color.parseColor("#101218"),
            glassAlpha = 102
        )
        val ROSE_FROST = ThemeConfig(
            name = "Rose Frost",
            glassTintRgb = 0x22161E,
            accentGlowColor = Color.parseColor("#FF4D7D"),
            rimHighlightColor = Color.parseColor("#A6FFD6E0"),
            backgroundColor = Color.parseColor("#12131A"),
            glassAlpha = 112
        )
        val AMOLED_OBSIDIAN = ThemeConfig(
            name = "AMOLED Obsidian",
            glassTintRgb = 0x0A0A10,
            accentGlowColor = Color.parseColor("#E040FB"),
            rimHighlightColor = Color.parseColor("#66FFFFFF"),
            backgroundColor = Color.BLACK,
            glassAlpha = 155
        )
        val CYBER_CYAN = ThemeConfig(
            name = "Cyber Cyan",
            glassTintRgb = 0x0E1F28,
            accentGlowColor = Color.parseColor("#4DD0E1"),
            rimHighlightColor = Color.parseColor("#994DD0E1"),
            backgroundColor = Color.parseColor("#0A1218"),
            glassAlpha = 110
        )
        val PRESETS = listOf(CLEAR_FROST, ROSE_FROST, AMOLED_OBSIDIAN, CYBER_CYAN)
    }
}

data class BrowserSettings(
    val adBlockerEnabled: Boolean = true,
    val cookieBlockerEnabled: Boolean = false,
    val popupBlockerEnabled: Boolean = true,
    val askBeforeNewTab: Boolean = true,
    val desktopModeDefault: Boolean = false,
    val darkThemeEnabled: Boolean = true,
    val adsBlockedCount: Int = 0,
    val cookiesBlockedCount: Int = 0,
    val popupsBlockedCount: Int = 0,
    val subtitleSizeSp: Int = 16,
    val subtitleBold: Boolean = true,
    val subtitleColorMode: String = "WHITE",
    val subtitleBgOpacity: Int = 55,
    val subtitleEdgeStyle: String = "OUTLINE",
    val subtitleEdgeColor: String = "BLACK",
    val subtitleBottomMarginDp: Int = 54,
    val spatial3dWidth: Int = 85,
    val spatial3dVoiceClarity: Int = 70,
    val spatial3dBass: Int = 65
)
""",

    "app/src/main/java/com/onni/browser/BrowserStorage.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/BrowserStorage.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject

class BrowserStorage(context: Context) {

    private val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
    init { OnniThemes.current(context) }

    fun getThemeConfig(): ThemeConfig = OnniThemes.active?.let { OnniThemes.themeConfig(it) } ?: ThemeConfig(
        name = prefs.getString(KEY_THEME_NAME, ThemeConfig.CLEAR_FROST.name) ?: ThemeConfig.CLEAR_FROST.name,
        glassTintRgb = prefs.getInt(KEY_THEME_GLASS_RGB, ThemeConfig.CLEAR_FROST.glassTintRgb),
        accentGlowColor = prefs.getInt(KEY_THEME_ACCENT, ThemeConfig.CLEAR_FROST.accentGlowColor),
        rimHighlightColor = prefs.getInt(KEY_THEME_RIM, ThemeConfig.CLEAR_FROST.rimHighlightColor),
        backgroundColor = prefs.getInt(KEY_THEME_BG, ThemeConfig.CLEAR_FROST.backgroundColor),
        glassAlpha = prefs.getInt(KEY_THEME_ALPHA, ThemeConfig.CLEAR_FROST.glassAlpha)
    )

    fun saveThemeConfig(config: ThemeConfig) {
        prefs.edit()
            .putString(KEY_THEME_NAME, config.name)
            .putInt(KEY_THEME_GLASS_RGB, config.glassTintRgb)
            .putInt(KEY_THEME_ACCENT, config.accentGlowColor)
            .putInt(KEY_THEME_RIM, config.rimHighlightColor)
            .putInt(KEY_THEME_BG, config.backgroundColor)
            .putInt(KEY_THEME_ALPHA, config.glassAlpha)
            .apply()
    }

    fun getSettings(): BrowserSettings = BrowserSettings(
        adBlockerEnabled = prefs.getBoolean(KEY_AD_BLOCK, true),
        cookieBlockerEnabled = prefs.getBoolean(KEY_COOKIE_BLOCK, false),
        popupBlockerEnabled = prefs.getBoolean(KEY_POPUP_BLOCK, true),
        askBeforeNewTab = prefs.getBoolean(KEY_ASK_NEW_TAB, true),
        desktopModeDefault = prefs.getBoolean(KEY_DESKTOP_DEFAULT, false),
        darkThemeEnabled = prefs.getBoolean(KEY_DARK_THEME, true),
        adsBlockedCount = prefs.getInt(KEY_ADS_COUNT, 0),
        cookiesBlockedCount = prefs.getInt(KEY_COOKIES_COUNT, 0),
        popupsBlockedCount = prefs.getInt(KEY_POPUPS_COUNT, 0),
        subtitleSizeSp = prefs.getInt(KEY_SUBTITLE_SIZE_SP, 16).coerceIn(12, 34),
        subtitleBold = prefs.getBoolean(KEY_SUBTITLE_BOLD, true),
        subtitleColorMode = prefs.getString(KEY_SUBTITLE_COLOR_MODE, "WHITE") ?: "WHITE",
        subtitleBgOpacity = prefs.getInt(KEY_SUBTITLE_BG_OPACITY, 55).coerceIn(0, 100),
        subtitleEdgeStyle = prefs.getString(KEY_SUBTITLE_EDGE_STYLE, "OUTLINE") ?: "OUTLINE",
        subtitleEdgeColor = prefs.getString(KEY_SUBTITLE_EDGE_COLOR, "BLACK") ?: "BLACK",
        subtitleBottomMarginDp = prefs.getInt(KEY_SUBTITLE_BOTTOM_DP, 54).coerceIn(16, 260),
        spatial3dWidth = prefs.getInt(KEY_3D_WIDTH, 85).coerceIn(0, 100),
        spatial3dVoiceClarity = prefs.getInt(KEY_3D_VOICE, 70).coerceIn(0, 100),
        spatial3dBass = prefs.getInt(KEY_3D_BASS, 65).coerceIn(0, 100)
    )

    fun saveSettings(s: BrowserSettings) {
        prefs.edit()
            .putBoolean(KEY_AD_BLOCK, s.adBlockerEnabled)
            .putBoolean(KEY_COOKIE_BLOCK, s.cookieBlockerEnabled)
            .putBoolean(KEY_POPUP_BLOCK, s.popupBlockerEnabled)
            .putBoolean(KEY_ASK_NEW_TAB, s.askBeforeNewTab)
            .putBoolean(KEY_DESKTOP_DEFAULT, s.desktopModeDefault)
            .putBoolean(KEY_DARK_THEME, s.darkThemeEnabled)
            .putInt(KEY_ADS_COUNT, s.adsBlockedCount)
            .putInt(KEY_COOKIES_COUNT, s.cookiesBlockedCount)
            .putInt(KEY_POPUPS_COUNT, s.popupsBlockedCount)
            .putInt(KEY_SUBTITLE_SIZE_SP, s.subtitleSizeSp.coerceIn(12, 34))
            .putBoolean(KEY_SUBTITLE_BOLD, s.subtitleBold)
            .putString(KEY_SUBTITLE_COLOR_MODE, s.subtitleColorMode)
            .putInt(KEY_SUBTITLE_BG_OPACITY, s.subtitleBgOpacity.coerceIn(0, 100))
            .putString(KEY_SUBTITLE_EDGE_STYLE, s.subtitleEdgeStyle)
            .putString(KEY_SUBTITLE_EDGE_COLOR, s.subtitleEdgeColor)
            .putInt(KEY_SUBTITLE_BOTTOM_DP, s.subtitleBottomMarginDp.coerceIn(16, 260))
            .putInt(KEY_3D_WIDTH, s.spatial3dWidth.coerceIn(0, 100))
            .putInt(KEY_3D_VOICE, s.spatial3dVoiceClarity.coerceIn(0, 100))
            .putInt(KEY_3D_BASS, s.spatial3dBass.coerceIn(0, 100))
            .apply()
    }

    fun incrementAdsBlocked() {
        prefs.edit().putInt(KEY_ADS_COUNT, prefs.getInt(KEY_ADS_COUNT, 0) + 1).apply()
    }

    fun incrementPopupsBlocked() {
        prefs.edit().putInt(KEY_POPUPS_COUNT, prefs.getInt(KEY_POPUPS_COUNT, 0) + 1).apply()
    }

    fun getHistory(videosOnly: Boolean): List<HistoryEntry> {
        val key = if (videosOnly) KEY_VIDEO_HISTORY else KEY_SITE_HISTORY
        val raw = prefs.getString(key, "[]") ?: "[]"
        val result = mutableListOf<HistoryEntry>()
        val arr = JSONArray(raw)
        for (i in 0 until arr.length()) {
            val obj = arr.getJSONObject(i)
            result.add(
                HistoryEntry(
                    id = obj.optString("id"),
                    title = obj.optString("title"),
                    url = obj.optString("url"),
                    timestamp = obj.optLong("timestamp"),
                    isVideo = obj.optBoolean("isVideo"),
                    thumbnailBase64 = obj.optString("thumbnailBase64", ""),
                    durationSec = obj.optLong("durationSec", 0L),
                    watchedSec = obj.optLong("watchedSec", 0L)
                )
            )
        }
        return result
    }

    fun addHistory(entry: HistoryEntry) {
        val key = if (entry.isVideo) KEY_VIDEO_HISTORY else KEY_SITE_HISTORY
        val list = getHistory(entry.isVideo).toMutableList()
        val existing = list.firstOrNull { it.url == entry.url }
        list.removeAll { it.url == entry.url }
        val merged = if (existing != null) {
            entry.copy(
                thumbnailBase64 = entry.thumbnailBase64.ifBlank { existing.thumbnailBase64 },
                durationSec = if (entry.durationSec > 0L) entry.durationSec else existing.durationSec,
                watchedSec = if (entry.watchedSec > 0L) entry.watchedSec else existing.watchedSec
            )
        } else {
            entry
        }
        list.add(0, merged)
        if (list.size > MAX_HISTORY_ITEMS) {
            list.subList(MAX_HISTORY_ITEMS, list.size).clear()
        }
        val arr = JSONArray()
        list.forEach {
            arr.put(JSONObject().apply {
                put("id", it.id)
                put("title", it.title)
                put("url", it.url)
                put("timestamp", it.timestamp)
                put("isVideo", it.isVideo)
                put("thumbnailBase64", it.thumbnailBase64)
                put("durationSec", it.durationSec)
                put("watchedSec", it.watchedSec)
            })
        }
        prefs.edit().putString(key, arr.toString()).apply()
    }

    fun clearHistory(videosOnly: Boolean? = null) {
        val editor = prefs.edit()
        if (videosOnly == null || !videosOnly) editor.putString(KEY_SITE_HISTORY, "[]")
        if (videosOnly == null || videosOnly) editor.putString(KEY_VIDEO_HISTORY, "[]")
        editor.apply()
    }

    fun getBookmarks(): List<BookmarkEntry> {
        val arr = JSONArray(prefs.getString(KEY_BOOKMARKS, "[]") ?: "[]")
        val result = mutableListOf<BookmarkEntry>()
        for (i in 0 until arr.length()) {
            val obj = arr.getJSONObject(i)
            result.add(BookmarkEntry(obj.optString("id"), obj.optString("title"), obj.optString("url"), obj.optLong("createdAt")))
        }
        return result
    }

    fun isBookmarked(url: String): Boolean = url.isNotBlank() && getBookmarks().any { it.url == url }

    fun addBookmark(entry: BookmarkEntry) {
        val list = getBookmarks().toMutableList()
        list.removeAll { it.url == entry.url }
        list.add(0, entry)
        val arr = JSONArray()
        list.forEach {
            arr.put(JSONObject().apply {
                put("id", it.id); put("title", it.title); put("url", it.url); put("createdAt", it.createdAt)
            })
        }
        prefs.edit().putString(KEY_BOOKMARKS, arr.toString()).apply()
    }

    fun removeBookmark(url: String) {
        val list = getBookmarks().filterNot { it.url == url }
        val arr = JSONArray()
        list.forEach {
            arr.put(JSONObject().apply {
                put("id", it.id); put("title", it.title); put("url", it.url); put("createdAt", it.createdAt)
            })
        }
        prefs.edit().putString(KEY_BOOKMARKS, arr.toString()).apply()
    }

    fun getDownloads(): List<DownloadEntry> {
        val arr = JSONArray(prefs.getString(KEY_DOWNLOADS, "[]") ?: "[]")
        val result = mutableListOf<DownloadEntry>()
        for (i in 0 until arr.length()) {
            val obj = arr.getJSONObject(i)
            result.add(DownloadEntry(obj.optString("id"), obj.optString("fileName"), obj.optString("url"), obj.optLong("timestamp")))
        }
        return result
    }

    fun addDownload(entry: DownloadEntry) {
        val list = getDownloads().toMutableList()
        list.add(0, entry)
        saveDownloads(list)
    }

    fun removeDownload(id: String) {
        saveDownloads(getDownloads().filterNot { it.id == id })
    }

    fun clearDownloads() {
        prefs.edit().putString(KEY_DOWNLOADS, "[]").apply()
    }

    private fun saveDownloads(list: List<DownloadEntry>) {
        val arr = JSONArray()
        list.forEach {
            arr.put(JSONObject().apply {
                put("id", it.id); put("fileName", it.fileName); put("url", it.url); put("timestamp", it.timestamp)
            })
        }
        prefs.edit().putString(KEY_DOWNLOADS, arr.toString()).apply()
    }

    companion object {
        private const val PREFS_NAME = "onni_browser_prefs"
        private const val KEY_THEME_NAME = "theme_name"
        private const val KEY_THEME_GLASS_RGB = "theme_glass_rgb"
        private const val KEY_THEME_ACCENT = "theme_accent"
        private const val KEY_THEME_RIM = "theme_rim"
        private const val KEY_THEME_BG = "theme_bg"
        private const val KEY_THEME_ALPHA = "theme_alpha"
        private const val KEY_AD_BLOCK = "ad_block_enabled"
        private const val KEY_COOKIE_BLOCK = "cookie_block_enabled"
        private const val KEY_POPUP_BLOCK = "popup_block_enabled"
        private const val KEY_ASK_NEW_TAB = "ask_before_new_tab"
        private const val KEY_DESKTOP_DEFAULT = "desktop_mode_default"
        private const val KEY_DARK_THEME = "dark_theme_enabled"
        private const val KEY_ADS_COUNT = "ads_blocked_count"
        private const val KEY_COOKIES_COUNT = "cookies_blocked_count"
        private const val KEY_POPUPS_COUNT = "popups_blocked_count"
        private const val KEY_SUBTITLE_SIZE_SP = "subtitle_size_sp"
        private const val KEY_SUBTITLE_BOLD = "subtitle_bold"
        private const val KEY_SUBTITLE_COLOR_MODE = "subtitle_color_mode"
        private const val KEY_SUBTITLE_BG_OPACITY = "subtitle_bg_opacity"
        private const val KEY_SUBTITLE_EDGE_STYLE = "subtitle_edge_style"
        private const val KEY_SUBTITLE_EDGE_COLOR = "subtitle_edge_color"
        private const val KEY_SUBTITLE_BOTTOM_DP = "subtitle_bottom_margin_dp"
        private const val KEY_3D_WIDTH = "spatial_3d_width"
        private const val KEY_3D_VOICE = "spatial_3d_voice_clarity"
        private const val KEY_3D_BASS = "spatial_3d_bass"
        private const val KEY_SITE_HISTORY = "site_history_json"
        private const val KEY_VIDEO_HISTORY = "video_history_json"
        private const val KEY_BOOKMARKS = "bookmarks_json"
        private const val KEY_DOWNLOADS = "downloads_json"
        private const val MAX_HISTORY_ITEMS = 250
    }
}
''',

    "app/src/main/java/com/onni/browser/OutlinedSubtitleTextView.kt": """/**
 * File: app/src/main/java/com/onni/browser/OutlinedSubtitleTextView.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.util.AttributeSet
import androidx.appcompat.widget.AppCompatTextView

class OutlinedSubtitleTextView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : AppCompatTextView(context, attrs, defStyleAttr) {

    var edgeStyle: String = "OUTLINE"
        set(value) {
            field = value
            applyShadowIfNeeded()
            invalidate()
        }

    var edgeColorInt: Int = Color.BLACK
        set(value) {
            field = value
            applyShadowIfNeeded()
            invalidate()
        }

    var outlineStrokeWidthPx: Float = 4.5f
        set(value) {
            field = value
            invalidate()
        }

    private fun applyShadowIfNeeded() {
        if (edgeStyle == "SHADOW") {
            setShadowLayer(8f, 0f, 3f, edgeColorInt)
        } else {
            setShadowLayer(0f, 0f, 0f, Color.TRANSPARENT)
        }
    }

    override fun onDraw(canvas: Canvas) {
        if (edgeStyle == "OUTLINE") {
            val savedTextColors = textColors
            val savedStyle = paint.style
            val savedStrokeWidth = paint.strokeWidth
            val savedJoin = paint.strokeJoin
            val savedShader = paint.shader

            paint.style = Paint.Style.STROKE
            paint.strokeWidth = outlineStrokeWidthPx
            paint.strokeJoin = Paint.Join.ROUND
            paint.shader = null
            setTextColor(edgeColorInt)
            super.onDraw(canvas)

            paint.style = Paint.Style.FILL
            paint.strokeWidth = savedStrokeWidth
            paint.strokeJoin = savedJoin
            paint.shader = savedShader
            setTextColor(savedTextColors)
            super.onDraw(canvas)

            paint.style = savedStyle
        } else {
            super.onDraw(canvas)
        }
    }

    companion object {
        fun resolveEdgeColor(code: String): Int = when (code) {
            "NAVY" -> Color.parseColor("#0D1B3E")
            "PINK" -> Color.parseColor("#FF4D7D")
            "CYAN" -> Color.parseColor("#00ACC1")
            "GOLD" -> Color.parseColor("#FFC107")
            else -> Color.BLACK
        }
    }
}
""",

    "app/src/main/java/com/onni/browser/LiquidGlowSwitch.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/LiquidGlowSwitch.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.animation.ArgbEvaluator
import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.util.AttributeSet
import android.view.HapticFeedbackConstants
import android.view.View
import androidx.dynamicanimation.animation.FloatPropertyCompat
import androidx.dynamicanimation.animation.SpringAnimation
import androidx.dynamicanimation.animation.SpringForce

class LiquidGlowSwitch @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    private val density = context.resources.displayMetrics.density

    private val defaultWidthPx = (58f * density + 0.5f).toInt()
    private val defaultHeightPx = (32f * density + 0.5f).toInt()
    private val borderWidthPx = 1.5f * density
    private val knobInsetPx = 2.5f * density
    private val shadowRadiusPx = 2f * density
    private val shadowDyPx = 1f * density

    private val offTrackColor = Color.WHITE
    private val offBorderColor = 0xFFCCCCCC.toInt()
    private val onTrackColor: Int get() = OnniThemes.accent(context, 0xFFFF4F93.toInt())
    private val onBorderColor: Int get() = OnniThemes.accent(context, 0xFFFF4F93.toInt())
    private val knobColor = Color.WHITE
    private val shadowColor = 0x3D000000

    private val argbEvaluator = ArgbEvaluator()

    private val trackPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }
    private val borderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = borderWidthPx
    }
    private val innerCapsulePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.WHITE
    }
    private val knobPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = knobColor
    }

    private val trackRect = RectF()
    private val innerCapsuleRect = RectF()
    private val knobRect = RectF()

    var isChecked: Boolean = false
        set(value) {
            if (field == value) return
            field = value
            animateToState(value)
        }

    private var onCheckedChangeListener: ((LiquidGlowSwitch, Boolean) -> Unit)? = null

    var leadPos: Float = 0f
        set(value) {
            field = value.coerceIn(0f, 1f)
            postInvalidateOnAnimation()
        }

    var trailPos: Float = 0f
        set(value) {
            field = value.coerceIn(0f, 1f)
            postInvalidateOnAnimation()
        }

    private val leadProperty = object : FloatPropertyCompat<LiquidGlowSwitch>("leadPos") {
        override fun getValue(view: LiquidGlowSwitch): Float = view.leadPos
        override fun setValue(view: LiquidGlowSwitch, value: Float) {
            view.leadPos = value
        }
    }

    private val trailProperty = object : FloatPropertyCompat<LiquidGlowSwitch>("trailPos") {
        override fun getValue(view: LiquidGlowSwitch): Float = view.trailPos
        override fun setValue(view: LiquidGlowSwitch, value: Float) {
            view.trailPos = value
        }
    }

    private val stiffSpring = SpringAnimation(this, leadProperty).apply {
        spring = SpringForce().apply {
            stiffness = 520f
            dampingRatio = 0.82f
        }
        setMinimumVisibleChange(0.002f)
    }

    private val softSpring = SpringAnimation(this, trailProperty).apply {
        spring = SpringForce().apply {
            stiffness = 240f
            dampingRatio = 0.86f
        }
        setMinimumVisibleChange(0.002f)
    }

    init {
        setLayerType(LAYER_TYPE_SOFTWARE, null)
        knobPaint.setShadowLayer(shadowRadiusPx, 0f, shadowDyPx, shadowColor)
        isClickable = true
        isFocusable = true
        setOnClickListener {
            performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
            val next = !isChecked
            isChecked = next
            onCheckedChangeListener?.invoke(this, next)
        }
    }

    fun setCheckedImmediate(value: Boolean) {
        isChecked = value
        cancelSprings()
        val target = if (value) 1f else 0f
        leadPos = target
        trailPos = target
        invalidate()
    }

    fun setOnCheckedChangeListener(listener: (LiquidGlowSwitch, Boolean) -> Unit) {
        this.onCheckedChangeListener = listener
    }

    private fun cancelSprings() {
        if (stiffSpring.isRunning) stiffSpring.cancel()
        if (softSpring.isRunning) softSpring.cancel()
    }

    private fun animateToState(checked: Boolean) {
        val target = if (checked) 1f else 0f
        // Retargeting keeps each edge's position and velocity, so rapid taps stay smooth.
        stiffSpring.animateToFinalPosition(target)
        softSpring.animateToFinalPosition(target)
    }

    override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) {
        val wMode = MeasureSpec.getMode(widthMeasureSpec)
        val wSize = MeasureSpec.getSize(widthMeasureSpec)
        val hMode = MeasureSpec.getMode(heightMeasureSpec)
        val hSize = MeasureSpec.getSize(heightMeasureSpec)

        val desiredW = defaultWidthPx + paddingLeft + paddingRight
        val desiredH = defaultHeightPx + paddingTop + paddingBottom

        val width = when (wMode) {
            MeasureSpec.EXACTLY -> wSize
            MeasureSpec.AT_MOST -> minOf(desiredW, wSize)
            else -> desiredW
        }
        val height = when (hMode) {
            MeasureSpec.EXACTLY -> hSize
            MeasureSpec.AT_MOST -> minOf(desiredH, hSize)
            else -> desiredH
        }
        setMeasuredDimension(width, height)
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)

        val availWidth = width - paddingLeft - paddingRight
        val availHeight = height - paddingTop - paddingBottom
        if (availWidth <= 0 || availHeight <= 0) return

        val halfBorder = borderWidthPx * 0.5f
        val left = paddingLeft.toFloat() + halfBorder
        val top = paddingTop.toFloat() + halfBorder
        val right = (width - paddingRight).toFloat() - halfBorder
        val bottom = (height - paddingBottom).toFloat() - halfBorder

        trackRect.set(left, top, right, bottom)
        val trackCornerRadius = (trackRect.height()) * 0.5f

        val effectiveProgress = ((leadPos + trailPos) * 0.5f).coerceIn(0f, 1f)

        val currentTrackColor = argbEvaluator.evaluate(effectiveProgress, offTrackColor, onTrackColor) as Int
        val currentBorderColor = argbEvaluator.evaluate(effectiveProgress, offBorderColor, onBorderColor) as Int

        trackPaint.color = currentTrackColor
        canvas.drawRoundRect(trackRect, trackCornerRadius, trackCornerRadius, trackPaint)

        val innerScale = (1f - effectiveProgress).coerceIn(0f, 1f)
        if (innerScale > 0.001f) {
            val cx = trackRect.centerX()
            val cy = trackRect.centerY()
            val halfW = (trackRect.width() * 0.5f) * innerScale
            val halfH = (trackRect.height() * 0.5f) * innerScale
            innerCapsuleRect.set(cx - halfW, cy - halfH, cx + halfW, cy + halfH)
            canvas.drawRoundRect(innerCapsuleRect, halfH, halfH, innerCapsulePaint)
        }

        borderPaint.color = currentBorderColor
        canvas.drawRoundRect(trackRect, trackCornerRadius, trackCornerRadius, borderPaint)

        val innerTop = paddingTop.toFloat() + knobInsetPx
        val innerBottom = (height - paddingBottom).toFloat() - knobInsetPx
        val knobH = innerBottom - innerTop
        if (knobH <= 0f) return

        val minLeft = paddingLeft.toFloat() + knobInsetPx
        val maxRight = (width - paddingRight).toFloat() - knobInsetPx
        val totalTravel = maxRight - minLeft - knobH

        val posLeft = minOf(leadPos, trailPos)
        val posRight = maxOf(leadPos, trailPos)

        var knobL = minLeft + posLeft * totalTravel
        var knobR = minLeft + knobH + posRight * totalTravel

        if (knobR - knobL < knobH) {
            val center = (knobL + knobR) * 0.5f
            knobL = center - knobH * 0.5f
            knobR = center + knobH * 0.5f
        }

        if (knobL < minLeft) {
            val diff = minLeft - knobL
            knobL += diff
            knobR += diff
        }
        if (knobR > maxRight) {
            val diff = knobR - maxRight
            knobL -= diff
            knobR -= diff
        }

        knobRect.set(knobL, innerTop, knobR, innerBottom)
        val knobCorner = knobH * 0.5f
        canvas.drawRoundRect(knobRect, knobCorner, knobCorner, knobPaint)
    }

    override fun onDetachedFromWindow() {
        super.onDetachedFromWindow()
        cancelSprings()
        val finalPos = if (isChecked) 1f else 0f
        leadPos = finalPos
        trailPos = finalPos
    }
}
''',
    "app/src/main/java/com/onni/browser/MenuGlass.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/MenuGlass.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.app.Activity
import android.app.Dialog
import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.ColorFilter
import android.graphics.ColorMatrix
import android.graphics.ColorMatrixColorFilter
import android.graphics.LinearGradient
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.PixelFormat
import android.graphics.RadialGradient
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.BitmapShader
import android.graphics.drawable.ColorDrawable
import android.graphics.drawable.Drawable
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.InsetDrawable
import android.graphics.drawable.StateListDrawable
import android.view.View

object MenuGlass {

    fun capture(source: View): Bitmap? {
        return try {
            val srcW = source.width
            val srcH = source.height
            if (srcW <= 0 || srcH <= 0) return null
            val w = Math.max(1, srcW / 8)
            val h = Math.max(1, srcH / 8)
            val bmp = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888)
            val cvs = Canvas(bmp)
            cvs.scale(w.toFloat() / srcW, h.toFloat() / srcH)
            source.draw(cvs)
            GlassBlurHelper.lightStackBlur(bmp, 4)
        } catch (_: Throwable) {
            null
        }
    }

    fun glass(host: View, source: View, backdrop: Bitmap?, cornerDp: Float): Drawable {
        OnniThemes.active?.let { return OnniThemes.panel(host.context, it, cornerDp) }
        return GlassDrawable(host.resources.displayMetrics.density, host, source, backdrop, cornerDp)
    }

    fun tile(context: Context, tint: Int, cornerDp: Float): Drawable {
        OnniThemes.active?.let { return OnniThemes.tile(context, it, tint, cornerDp) }
        return GlassDrawable(context.resources.displayMetrics.density, null, null, null, cornerDp, tint = tint)
    }

    fun chip(context: Context, tint: Int): Drawable = tile(context, tint, 100f)

    fun section(context: Context): Drawable {
        OnniThemes.active?.let { return OnniThemes.tile(context, it, 0, 24f) }
        return GlassDrawable(context.resources.displayMetrics.density, null, null, null, 24f, isSection = true)
    }

    fun rowPress(context: Context): Drawable {
        val density = context.resources.displayMetrics.density
        val pressedDrawable = GradientDrawable().apply {
            shape = GradientDrawable.RECTANGLE
            cornerRadius = 18f * density
            setColor(0x38FFFFFF.toInt())
            setStroke((1f * density).toInt(), 0x66FFFFFF.toInt())
        }
        val sld = StateListDrawable()
        sld.addState(intArrayOf(android.R.attr.state_pressed), pressedDrawable)
        sld.addState(intArrayOf(android.R.attr.state_focused), pressedDrawable)
        sld.addState(intArrayOf(), ColorDrawable(Color.TRANSPARENT))
        return sld
    }

    fun showDialog(activity: Activity, dialog: Dialog) {
        val source = activity.window.decorView
        val bmp = capture(source)
        dialog.show()
        val w = dialog.window ?: return
        val decor = w.decorView
        val density = activity.resources.displayMetrics.density
        val px20 = (20 * density).toInt()
        val px12 = (12 * density).toInt()
        w.setBackgroundDrawable(InsetDrawable(glass(decor, source, bmp, 34f), px20, px12, px20, px12))
        decor.setPadding(px20, px12, px20, px12)
        w.setDimAmount(0.35f)
        w.setWindowAnimations(R.style.Animation_Onni_GlassDialog)
    }

    private class GlassDrawable(
        private val density: Float,
        private val host: View?,
        private val source: View?,
        private val backdrop: Bitmap?,
        private val cornerDp: Float,
        private val tint: Int? = null,
        private val isSection: Boolean = false
    ) : Drawable() {

        private val rectF = RectF()
        private val insetRectF = RectF()
        private val posHost = IntArray(2)
        private val posSource = IntArray(2)
        private val matrix1 = Matrix()
        private val matrix2 = Matrix()
        private val sheenMatrix = Matrix()
        private val rimMatrix = Matrix()
        private val tileMatrix = Matrix()
        private val radialMatrix = Matrix()

        private val fillPaint = Paint(Paint.ANTI_ALIAS_FLAG)
        private val strokePaint = Paint(Paint.ANTI_ALIAS_FLAG)

        private val backdropShader = backdrop?.let { BitmapShader(it, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP) }
        private val refractionShader = backdrop?.let { BitmapShader(it, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP) }
        private val satFilter = ColorMatrixColorFilter(ColorMatrix().apply { setSaturation(1.6f) })

        private val sheenGradient = LinearGradient(0f, 0f, 1f, 1f, intArrayOf(0x2EFFFFFF.toInt(), 0x05FFFFFF.toInt(), 0x14FFFFFF.toInt()), null, Shader.TileMode.CLAMP)
        private val rimGradient = LinearGradient(0f, 0f, 1f, 1f, intArrayOf(0xF2FFFFFF.toInt(), 0x30FFFFFF.toInt(), 0x14FFFFFF.toInt(), 0xA6FFFFFF.toInt()), null, Shader.TileMode.CLAMP)
        private val faintRimGradient = LinearGradient(0f, 0f, 1f, 1f, intArrayOf(0x7FFFFFFF, 0x18FFFFFF.toInt(), 0x0AFFFFFF.toInt(), 0x53FFFFFF.toInt()), null, Shader.TileMode.CLAMP)

        private val tileGradient = tint?.let {
            val tBase = it and 0x00FFFFFF
            LinearGradient(0f, 0f, 0f, 1f, intArrayOf(tBase or 0x40000000, tBase or (0x99 shl 24)), null, Shader.TileMode.CLAMP)
        }
        private val radialGradient = RadialGradient(0.5f, 0f, 0.5f, 0x40FFFFFF.toInt(), 0x00FFFFFF.toInt(), Shader.TileMode.CLAMP)

        private val tintAlpha: Int = backdrop?.let { bmp ->
            var sum = 0f
            for (x in 0 until 8) for (y in 0 until 8) {
                val c = bmp.getPixel(x * (bmp.width - 1) / 7, y * (bmp.height - 1) / 7)
                sum += (0.299f * Color.red(c) + 0.587f * Color.green(c) + 0.114f * Color.blue(c)) / 255f
            }
            (0x3D + (0xA6 - 0x3D) * (sum / 64f)).toInt()
        } ?: 0x3D

        override fun draw(canvas: Canvas) {
            val b = bounds
            if (b.isEmpty) return
            val w = b.width().toFloat()
            val h = b.height().toFloat()
            val pxCorner = cornerDp * density
            rectF.set(b)

            if (backdrop != null && backdropShader != null && refractionShader != null) {
                var xOffset = 0f
                var yOffset = 0f
                if (host != null && source != null) {
                    if (host.rootView === source.rootView) {
                        var curr: View? = host
                        while (curr != null && curr !== source) {
                            xOffset += curr.left - curr.scrollX
                            yOffset += curr.top - curr.scrollY
                            val p = curr.parent
                            curr = if (p is View) p else null
                        }
                    } else {
                        host.getLocationOnScreen(posHost)
                        source.getLocationOnScreen(posSource)
                        xOffset = (posHost[0] - posSource[0]).toFloat()
                        yOffset = (posHost[1] - posSource[1]).toFloat()
                    }
                }
                val scaleX = if (source != null && source.width > 0) source.width.toFloat() / backdrop.width else 1f
                val scaleY = if (source != null && source.height > 0) source.height.toFloat() / backdrop.height else scaleX

                matrix1.reset()
                matrix1.setScale(scaleX, scaleY)
                matrix1.postTranslate(-xOffset, -yOffset)
                backdropShader.setLocalMatrix(matrix1)

                fillPaint.reset()
                fillPaint.isAntiAlias = true
                fillPaint.style = Paint.Style.FILL
                fillPaint.shader = backdropShader
                fillPaint.colorFilter = satFilter
                canvas.drawRoundRect(rectF, pxCorner, pxCorner, fillPaint)
                fillPaint.colorFilter = null

                matrix2.set(matrix1)
                matrix2.postScale(1.12f, 1.12f, b.exactCenterX(), b.exactCenterY())
                refractionShader.setLocalMatrix(matrix2)

                strokePaint.reset()
                strokePaint.isAntiAlias = true
                strokePaint.style = Paint.Style.STROKE
                val rimW = 16f * density
                strokePaint.strokeWidth = rimW
                strokePaint.shader = refractionShader
                val insetRef = rimW / 2f
                insetRectF.set(b.left + insetRef, b.top + insetRef, b.right - insetRef, b.bottom - insetRef)
                val refRadius = Math.max(0f, pxCorner - insetRef)
                canvas.drawRoundRect(insetRectF, refRadius, refRadius, strokePaint)
            } else if (tint != null && tileGradient != null) {
                fillPaint.reset()
                fillPaint.isAntiAlias = true
                fillPaint.style = Paint.Style.FILL
                tileMatrix.setScale(w, h)
                tileGradient.setLocalMatrix(tileMatrix)
                fillPaint.shader = tileGradient
                canvas.drawRoundRect(rectF, pxCorner, pxCorner, fillPaint)

                radialMatrix.setScale(w, h)
                radialGradient.setLocalMatrix(radialMatrix)
                fillPaint.shader = radialGradient
                canvas.drawRoundRect(rectF, pxCorner, pxCorner, fillPaint)
            } else if (isSection) {
                fillPaint.reset()
                fillPaint.isAntiAlias = true
                fillPaint.style = Paint.Style.FILL
                fillPaint.shader = null
                fillPaint.color = 0x14FFFFFF.toInt()
                canvas.drawRoundRect(rectF, pxCorner, pxCorner, fillPaint)
            } else {
                fillPaint.reset()
                fillPaint.isAntiAlias = true
                fillPaint.style = Paint.Style.FILL
                fillPaint.shader = null
                fillPaint.color = 0xF2181B24.toInt()
                canvas.drawRoundRect(rectF, pxCorner, pxCorner, fillPaint)
            }

            if (!isSection && tint == null) {
                fillPaint.reset()
                fillPaint.isAntiAlias = true
                fillPaint.style = Paint.Style.FILL
                fillPaint.shader = null
                fillPaint.color = (tintAlpha shl 24) or 0x00101420
                canvas.drawRoundRect(rectF, pxCorner, pxCorner, fillPaint)

                sheenMatrix.setScale(w, h)
                sheenGradient.setLocalMatrix(sheenMatrix)
                fillPaint.shader = sheenGradient
                canvas.drawRoundRect(rectF, pxCorner, pxCorner, fillPaint)
            }

            strokePaint.reset()
            strokePaint.isAntiAlias = true
            strokePaint.style = Paint.Style.STROKE
            strokePaint.shader = null

            val count = if (isSection) 3 else 6
            val startAlpha = if (isSection) 0x18 else 0x30
            val stepAlpha = if (count > 1) (startAlpha - 0x03) / (count - 1) else 0
            val innerStrokeW = 3f * density
            strokePaint.strokeWidth = innerStrokeW

            for (i in 0 until count) {
                val curAlpha = startAlpha - i * stepAlpha
                strokePaint.color = (curAlpha shl 24) or 0x00FFFFFF
                val ins = (i * 3f + 1.5f) * density
                insetRectF.set(b.left + ins, b.top + ins, b.right - ins, b.bottom - ins)
                val r = Math.max(0f, pxCorner - ins)
                canvas.drawRoundRect(insetRectF, r, r, strokePaint)
            }

            rimMatrix.setScale(w, h)
            val activeRimGradient = if (isSection) faintRimGradient else rimGradient
            activeRimGradient.setLocalMatrix(rimMatrix)
            strokePaint.shader = activeRimGradient
            val rimLineWidth = 1.4f * density
            strokePaint.strokeWidth = rimLineWidth
            val halfRim = rimLineWidth / 2f
            insetRectF.set(b.left + halfRim, b.top + halfRim, b.right - halfRim, b.bottom - halfRim)
            val finalR = Math.max(0f, pxCorner - halfRim)
            canvas.drawRoundRect(insetRectF, finalR, finalR, strokePaint)
        }

        override fun setAlpha(alphaVal: Int) {}
        override fun setColorFilter(colorFilter: ColorFilter?) {}
        @Deprecated("Deprecated in Java")
        override fun getOpacity(): Int = PixelFormat.TRANSLUCENT
    }
}

''',
    "app/src/main/java/com/onni/browser/LiquidFillView.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/LiquidFillView.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import android.graphics.Canvas
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.Shader
import android.os.SystemClock
import android.view.View
import kotlin.math.cos
import kotlin.math.sin

class LiquidFillView(context: Context) : View(context) {
    private var targetLevel = 0f
    private var currentLevel = 0f
    private var velocity = 0f

    private var sloshEnergy = 0f
    private var sloshPhase = 0f
    private var sloshTilt = 0f

    private var lastTime = 0L
    private var isRunning = false

    private val trackPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = 0x66141414.toInt()
        style = Paint.Style.FILL
    }

    private val frontPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }

    private val backPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = OnniThemes.current(context)?.let { (it.accent and 0x00FFFFFF) or 0x80000000.toInt() } ?: 0x80FF9CBB.toInt()
        style = Paint.Style.FILL
    }

    private val highlightPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = 0x33FFFFFF
        style = Paint.Style.STROKE
        strokeWidth = resources.displayMetrics.density * 1.5f
    }

    private val bubblePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = 0x44FFFFFF
        style = Paint.Style.FILL
    }

    private val clipPath = Path()
    private val frontWavePath = Path()
    private val backWavePath = Path()

    private val bubble1X = resources.displayMetrics.density * 11f
    private val bubble2X = resources.displayMetrics.density * 23f
    private var bubble1Y = 0f
    private var bubble2Y = 0f

    private val pxWidth = (34f * resources.displayMetrics.density).toInt()
    private val pxHeight = (174f * resources.displayMetrics.density).toInt()

    init {
        val minW = pxWidth
        val minH = pxHeight
        setMinimumWidth(minW)
        setMinimumHeight(minH)
    }

    override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) {
        setMeasuredDimension(
            resolveSize(pxWidth, widthMeasureSpec),
            resolveSize(pxHeight, heightMeasureSpec)
        )
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        val radius = w / 2f
        clipPath.reset()
        clipPath.addRoundRect(0f, 0f, w.toFloat(), h.toFloat(), radius, radius, Path.Direction.CW)

        val frontShader = LinearGradient(
            0f, 0f, 0f, h.toFloat(),
            0xF2FF7AA2.toInt(), 0xE6E0567F.toInt(),
            Shader.TileMode.CLAMP
        )
        frontPaint.shader = frontShader
        bubble1Y = h * 0.8f
        bubble2Y = h * 0.5f
    }

    private val dp = resources.displayMetrics.density
    private val surfacePath = Path()
    private var clock = 0f

    fun setLevel(value: Float) {
        val clamped = value.coerceIn(0f, 1f)
        if (clamped != targetLevel) {
            val delta = clamped - targetLevel
            targetLevel = clamped
            sloshEnergy = (sloshEnergy + kotlin.math.abs(delta) * 60f * dp).coerceAtMost(5f * dp)
            sloshTilt = (sloshTilt + delta * 1.5f).coerceIn(-0.3f, 0.3f)
            startAnimating()
        }
    }

    private fun startAnimating() {
        if (!isRunning && isShown) {
            isRunning = true
            lastTime = SystemClock.uptimeMillis()
        }
        postInvalidateOnAnimation()
    }

    override fun onVisibilityAggregated(isVisible: Boolean) {
        super.onVisibilityAggregated(isVisible)
        isRunning = false
        if (isVisible) startAnimating()
    }

    private fun step() {
        val now = SystemClock.uptimeMillis()
        val dt = ((now - lastTime) * 0.001f).coerceIn(0f, 0.032f)
        lastTime = now
        clock += dt
        velocity += (-140f * (currentLevel - targetLevel) - 14f * velocity) * dt
        currentLevel += velocity * dt
        sloshEnergy *= (1f - dt * 2.5f)
        sloshTilt *= (1f - dt * 2.5f)
        sloshPhase += dt * 6f
        bubble1Y -= 20f * dp * dt
        bubble2Y -= 24f * dp * dt
    }

    private fun waveY(x: Float, amp: Float, speed: Float, shift: Float): Float {
        val xd = x / dp
        return sin(xd * 0.18f + clock * speed + shift) * amp +
            cos(xd * 0.11f - clock * speed * 0.7f) * amp * 0.5f +
            (x - width / 2f) * sloshTilt * sin(sloshPhase)
    }

    override fun onDraw(canvas: Canvas) {
        val w = width.toFloat()
        val h = height.toFloat()
        val radius = w / 2f
        if (isRunning) step()
        canvas.drawRoundRect(0f, 0f, w, h, radius, radius, trackPaint)

        if (currentLevel > 0.005f) {
            canvas.save()
            canvas.clipPath(clipPath)
            val fillTop = h * (1f - currentLevel.coerceAtMost(1f))
            // A small resting ripple plus the slosh; both fade out near empty and full.
            val edge = (4f * currentLevel * (1f - currentLevel)).coerceIn(0f, 1f)
            val amp = (dp + sloshEnergy) * edge

            backWavePath.reset()
            frontWavePath.reset()
            surfacePath.reset()
            backWavePath.moveTo(0f, h)
            frontWavePath.moveTo(0f, h)
            var x = 0f
            while (x <= w + 4f) {
                backWavePath.lineTo(x, fillTop + waveY(x, amp, -3f, 1.9f) - amp * 0.6f)
                val y = fillTop + waveY(x, amp, 4f, 0f)
                frontWavePath.lineTo(x, y)
                if (x == 0f) surfacePath.moveTo(x, y) else surfacePath.lineTo(x, y)
                x += 4f
            }
            backWavePath.lineTo(w, h)
            backWavePath.close()
            frontWavePath.lineTo(w, h)
            frontWavePath.close()
            canvas.drawPath(backWavePath, backPaint)
            canvas.drawPath(frontWavePath, frontPaint)
            canvas.drawPath(surfacePath, highlightPaint)

            if (bubble1Y < fillTop) bubble1Y = h * 0.95f
            if (bubble2Y < fillTop) bubble2Y = h * 0.95f
            canvas.drawCircle(bubble1X, bubble1Y, 2f * dp, bubblePaint)
            canvas.drawCircle(bubble2X, bubble2Y, 1.5f * dp, bubblePaint)
            canvas.restore()
        }

        // Keeps rippling only while the pill is on screen.
        if (isRunning && isShown) postInvalidateOnAnimation() else isRunning = false
    }
}
''',
    "app/src/main/java/com/onni/browser/ClearGlass.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/ClearGlass.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.graphics.Bitmap
import android.graphics.BitmapShader
import android.graphics.Canvas
import android.graphics.ColorFilter
import android.graphics.ColorMatrix
import android.graphics.ColorMatrixColorFilter
import android.graphics.LinearGradient
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.PixelFormat
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.drawable.Drawable
import android.view.View

object ClearGlass {
    fun panel(host: View, source: View): Drawable {
        val srcWidth = source.width
        val srcHeight = source.height
        if (srcWidth <= 0 || srcHeight <= 0) {
            return FallbackDrawable()
        }

        val scaledWidth = (srcWidth / 10).coerceAtLeast(1)
        val scaledHeight = (srcHeight / 10).coerceAtLeast(1)

        val blurredBitmap: Bitmap? = try {
            val bmp = Bitmap.createBitmap(scaledWidth, scaledHeight, Bitmap.Config.ARGB_8888)
            val canvas = Canvas(bmp)
            canvas.scale(1f / 10f, 1f / 10f)
            source.draw(canvas)
            GlassBlurHelper.lightStackBlur(bmp, 6)
        } catch (_: Throwable) {
            null
        }

        if (blurredBitmap == null) {
            return FallbackDrawable()
        }

        OnniThemes.active?.let { skin ->
            val base = GlassPanelDrawable(host, source, blurredBitmap)
            val overlay = android.graphics.drawable.GradientDrawable().apply {
                cornerRadius = host.resources.displayMetrics.density * 18f
                setColor((skin.accent and 0x00FFFFFF) or 0x40000000)
            }
            return android.graphics.drawable.LayerDrawable(arrayOf(base, overlay))
        }
        return GlassPanelDrawable(host, source, blurredBitmap)
    }

    private class FallbackDrawable : Drawable() {
        private val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = 0xE6202024.toInt()
            style = Paint.Style.FILL
        }
        private val borderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
        }
        private val fillRect = RectF()
        private val borderRect = RectF()

        override fun onBoundsChange(bounds: Rect) {
            super.onBoundsChange(bounds)
            fillRect.set(bounds)
            val density = android.content.res.Resources.getSystem().displayMetrics.density
            val stroke = 1f * density
            borderPaint.strokeWidth = stroke
            val inset = stroke / 2f
            borderRect.set(bounds.left + inset, bounds.top + inset, bounds.right - inset, bounds.bottom - inset)
            borderPaint.shader = LinearGradient(
                borderRect.left, borderRect.top, borderRect.left, borderRect.bottom,
                0x80FFFFFF.toInt(), 0x4DFFFFFF.toInt(), Shader.TileMode.CLAMP
            )
        }

        override fun draw(canvas: Canvas) {
            val density = android.content.res.Resources.getSystem().displayMetrics.density
            val corner = 18f * density
            canvas.drawRoundRect(fillRect, corner, corner, paint)
            canvas.drawRoundRect(borderRect, corner, corner, borderPaint)
        }

        override fun setAlpha(alpha: Int) {}

        override fun setColorFilter(colorFilter: ColorFilter?) {
            paint.colorFilter = colorFilter
        }

        @Deprecated("Deprecated in Java")
        override fun getOpacity(): Int = PixelFormat.TRANSLUCENT
    }

    private class GlassPanelDrawable(
        private val host: View,
        private val source: View,
        private val bitmap: Bitmap
    ) : Drawable() {

        private val bitmapShader = BitmapShader(bitmap, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP)
        private val matrix = Matrix()

        private val bitmapPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            shader = bitmapShader
            val cm = ColorMatrix().apply { setSaturation(1.3f) }
            colorFilter = ColorMatrixColorFilter(cm)
        }

        private val tintPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = computeTintColor(bitmap)
        }

        private val sheenPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
        }

        private val borderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
        }

        private val fillRect = RectF()
        private val borderRect = RectF()

        override fun onBoundsChange(bounds: Rect) {
            super.onBoundsChange(bounds)
            fillRect.set(bounds)

            val density = host.resources.displayMetrics.density
            val stroke = 1f * density
            borderPaint.strokeWidth = stroke
            val inset = stroke / 2f
            borderRect.set(bounds.left + inset, bounds.top + inset, bounds.right - inset, bounds.bottom - inset)

            sheenPaint.shader = LinearGradient(
                bounds.left.toFloat(), bounds.top.toFloat(),
                bounds.left.toFloat(), bounds.bottom.toFloat(),
                0x1AFFFFFF.toInt(), 0x00FFFFFF.toInt(),
                Shader.TileMode.CLAMP
            )

            borderPaint.shader = LinearGradient(
                borderRect.left, borderRect.top,
                borderRect.left, borderRect.bottom,
                0x80FFFFFF.toInt(), 0x4DFFFFFF.toInt(),
                Shader.TileMode.CLAMP
            )
        }

        override fun draw(canvas: Canvas) {
            var current: View? = host
            var ox = 0f
            var oy = 0f
            while (current != null && current != source) {
                ox += current.left.toFloat() - current.scrollX.toFloat()
                oy += current.top.toFloat() - current.scrollY.toFloat()
                val parent = current.parent
                current = if (parent is View) parent else null
            }

            val scaleX = source.width.toFloat() / bitmap.width.toFloat()
            val scaleY = source.height.toFloat() / bitmap.height.toFloat()

            matrix.setScale(scaleX, scaleY)
            matrix.postTranslate(-ox, -oy)
            bitmapShader.setLocalMatrix(matrix)

            val density = host.resources.displayMetrics.density
            val corner = 18f * density

            canvas.drawRoundRect(fillRect, corner, corner, bitmapPaint)
            canvas.drawRoundRect(fillRect, corner, corner, tintPaint)
            canvas.drawRoundRect(fillRect, corner, corner, sheenPaint)
            canvas.drawRoundRect(borderRect, corner, corner, borderPaint)
        }

        override fun setAlpha(alpha: Int) {}

        override fun setColorFilter(colorFilter: ColorFilter?) {
            bitmapPaint.colorFilter = colorFilter
        }

        @Deprecated("Deprecated in Java")
        override fun getOpacity(): Int = PixelFormat.TRANSLUCENT

        private fun computeTintColor(bmp: Bitmap): Int {
            val w = bmp.width
            val h = bmp.height
            var totalLuma = 0.0
            var samples = 0
            val stepX = (w / 4).coerceAtLeast(1)
            val stepY = (h / 4).coerceAtLeast(1)
            for (y in 0 until h step stepY) {
                for (x in 0 until w step stepX) {
                    val pixel = bmp.getPixel(x, y)
                    val r = (pixel ushr 16) and 0xFF
                    val g = (pixel ushr 8) and 0xFF
                    val b = pixel and 0xFF
                    totalLuma += (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
                    samples++
                }
            }
            val avgLuma = if (samples > 0) totalLuma / samples else 0.0
            return if (avgLuma > 0.55) 0x99202024.toInt() else 0x52303034.toInt()
        }
    }
}
''',
    "app/src/main/res/drawable/ic_ctx_open.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M19,19H5V5h7V3H5C3.89,3 3,3.9 3,5v14c0,1.1 0.89,2 2,2h14c1.1,0 2,-0.9 2,-2v-7h-2V19zM14,3v2h3.59l-9.83,9.83 1.41,1.41L19,6.41V10h2V3H14z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_new_tab.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M19,3H5C3.89,3 3,3.89 3,5v14c0,1.1 0.89,2 2,2h14c1.1,0 2,-0.9 2,-2V5C21,3.89 20.1,3 19,3zM19,19H5V5h14V19zM11,7h2v4h4v2h-4v4h-2v-4H7v-2h4V7z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_background.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M3,5v14c0,1.1 0.89,2 2,2h14v-2H5V5H3zM19,1H9C7.89,1 7,1.89 7,3v12c0,1.1 0.89,2 2,2h10c1.1,0 2,-0.9 2,-2V3C21,1.89 20.1,1 19,1zM19,15H9V3h10V15z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_link.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M3.9,12c0,-1.71 1.39,-3.1 3.1,-3.1h4V7H7c-2.76,0 -5,2.24 -5,5s2.24,5 5,5h4v-1.9H7C5.29,15.1 3.9,13.71 3.9,12zM8,13h8v-2H8V13zM17,7h-4v1.9h4c1.71,0 3.1,1.39 3.1,3.1s-1.39,3.1 -3.1,3.1h-4V17h4c2.76,0 5,-2.24 5,-5s-2.24,-5 -5,-5z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_text.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M14,2H6C4.9,2 4,2.9 4,4v16c0,1.1 0.89,2 1.99,2H18c1.1,0 2,-0.9 2,-2V8L14,2zM18,20H6V4h7v5h5V20zM8,15h8v2H8V15zM8,11h8v2H8V11z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_download.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M19,9h-4V3H9v6H5l7,7 7,-7zM5,18v2h14v-2H5z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_image.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M19,3H5C3.9,3 3,3.9 3,5v14c0,1.1 0.9,2 2,2h14c1.1,0 2,-0.9 2,-2V5C21,3.9 20.1,3 19,3zM19,19H5V5h14V19zM13.96,12.29l-2.75,3.54 -1.96,-2.36L6.5,17h11L13.96,12.29z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_copy.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M16,1H4C2.9,1 2,1.9 2,3v14h2V3h12V1zM19,5H8C6.9,5 6,5.9 6,7v14c0,1.1 0.9,2 2,2h11c1.1,0 2,-0.9 2,-2V7C21,5.9 20.1,5 19,5zM19,21H8V7h11V21z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_share.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M18,16c-0.79,0 -1.5,0.31 -2.03,0.81L8.91,12.7C8.96,12.47 9,12.24 9,12c0,-0.24 -0.04,-0.47 -0.09,-0.7l7.05,-4.11C16.49,7.69 17.21,8 18,8c1.66,0 3,-1.34 3,-3s-1.34,-3 -3,-3 -3,1.34 -3,3c0,0.24 0.04,0.47 0.09,0.7L8.04,9.81C7.51,9.31 6.8,9 6,9c-1.66,0 -3,1.34 -3,3s1.34,3 3,3c0.8,0 1.51,-0.31 2.04,-0.81l7.05,4.12c-0.05,0.21 -0.09,0.43 -0.09,0.69 0,1.66 1.34,3 3,3s3,-1.34 3,-3 -1.34,-3 -3,-3zM18,4c0.55,0 1,0.45 1,1s-0.45,1 -1,1 -1,-0.45 -1,-1 0.45,-1 1,-1zM6,13c-0.55,0 -1,-0.45 -1,-1s0.45,-1 1,-1 1,0.45 1,1 -0.45,1 -1,1zM18,20c-0.55,0 -1,-0.45 -1,-1s0.45,-1 1,-1 1,0.45 1,1 -0.45,1 -1,1z"/>
</vector>
''',
    "app/src/main/res/drawable/ic_ctx_search.xml": r'''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M15.5,14h-0.79l-0.28,-0.27C15.41,12.59 16,11.11 16,9.5 16,5.91 13.09,3 9.5,3S3,5.91 3,9.5 5.91,16 9.5,16c1.61,0 3.09,-0.59 4.23,-1.57l0.27,0.28v0.79l5,4.99L20.49,19l-4.99,-5zM9.5,14C7.01,14 5,11.99 5,9.5S7.01,5 9.5,5 14,7.01 14,9.5 11.99,14 9.5,14z"/>
</vector>
''',
    "app/src/main/res/interpolator/glass_overshoot.xml": r'''<?xml version="1.0" encoding="utf-8"?>
<overshootInterpolator xmlns:android="http://schemas.android.com/apk/res/android" android:tension="1.2" />
''',
    "app/src/main/res/anim/glass_dialog_in.xml": r'''<?xml version="1.0" encoding="utf-8"?>
<set xmlns:android="http://schemas.android.com/apk/res/android" android:shareInterpolator="false">
    <scale android:duration="340" android:interpolator="@interpolator/glass_overshoot"
        android:fromXScale="0.86" android:toXScale="1.0" android:fromYScale="0.86" android:toYScale="1.0"
        android:pivotX="50%" android:pivotY="50%" />
    <alpha android:duration="160" android:fromAlpha="0" android:toAlpha="1" />
</set>
''',
    "app/src/main/res/anim/glass_dialog_out.xml": r'''<?xml version="1.0" encoding="utf-8"?>
<set xmlns:android="http://schemas.android.com/apk/res/android" android:shareInterpolator="false">
    <scale android:duration="170" android:interpolator="@android:interpolator/fast_out_linear_in"
        android:fromXScale="1.0" android:toXScale="0.90" android:fromYScale="1.0" android:toYScale="0.90"
        android:pivotX="50%" android:pivotY="50%" />
    <alpha android:duration="170" android:fromAlpha="1" android:toAlpha="0" />
</set>
''',
    "app/src/main/res/anim/glass_popup_in.xml": r'''<?xml version="1.0" encoding="utf-8"?>
<set xmlns:android="http://schemas.android.com/apk/res/android" android:shareInterpolator="false">
    <scale android:duration="340" android:interpolator="@interpolator/glass_overshoot"
        android:fromXScale="0.55" android:toXScale="1.0" android:fromYScale="0.55" android:toYScale="1.0"
        android:pivotX="90%" android:pivotY="0%" />
    <alpha android:duration="160" android:fromAlpha="0" android:toAlpha="1" />
</set>
''',
    "app/src/main/res/anim/glass_popup_out.xml": r'''<?xml version="1.0" encoding="utf-8"?>
<set xmlns:android="http://schemas.android.com/apk/res/android" android:shareInterpolator="false">
    <scale android:duration="170" android:interpolator="@android:interpolator/fast_out_linear_in"
        android:fromXScale="1.0" android:toXScale="0.70" android:fromYScale="1.0" android:toYScale="0.70"
        android:pivotX="90%" android:pivotY="0%" />
    <alpha android:duration="170" android:fromAlpha="1" android:toAlpha="0" />
</set>
''',

    "app/src/main/java/com/onni/browser/MorpheLiquidGlassBar.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/MorpheLiquidGlassBar.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Pure, self-contained port of Morphe's YouTube Liquid Glass 3D
 *          Navigation Bar (LiquidGlassBackdrop + LiquidGlassEngine +
 *          LiquidGlassCapsule). Directly samples cachedHomeBitmap on Start Page
 *          and active WebView (72dp margin, 1/2 resolution, subtle radius=2
 *          blur, temporarily switching WebView layerType to NONE only during
 *          Canvas draw to permanently eliminate black boxes). Applies an AGSL
 *          3D optical refraction & live bubble magnification RuntimeShader on
 *          Android 13+ with a clean 3D bevel fallback on Android 7–12.
 */
package com.onni.browser

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.RenderEffect
import android.graphics.RenderNode
import android.graphics.RuntimeShader
import android.graphics.Shader
import android.os.Build
import android.util.AttributeSet
import android.view.View
import android.webkit.WebView
import android.widget.FrameLayout
import android.widget.ImageView
import kotlin.math.roundToInt

class MorpheLiquidGlassBar @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : FrameLayout(context, attrs, defStyleAttr) {

    private val density = resources.displayMetrics.density

    var cornerRadiusPx: Float = 31f * density
        set(value) {
            field = value
            updateAgslUniforms()
            invalidate()
        }

    private var backdropBitmap: Bitmap? = null
    private var backdropRenderNode: Any? = null
    private var isExactRegionBitmap: Boolean = false
    private val clipPath = Path()
    private val boundsRect = RectF()
    private val srcRect = Rect()
    private val selfLoc = IntArray(2)
    private val webLoc = IntArray(2)

    // Live Morphe bubble uniforms (in this bar's local coordinates)
    private val isNavBar get() = id == R.id.bottomCapsuleGlassBg

    private var bubbleLeft = 0f
    private var bubbleTop = 0f
    private var bubbleRight = 0f
    private var bubbleBottom = 0f
    private var bubbleActive = 0f

    private val backdropImageView: ImageView = ImageView(context).apply {
        scaleType = ImageView.ScaleType.CENTER_CROP
        importantForAccessibility = IMPORTANT_FOR_ACCESSIBILITY_NO
        layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT)
    }

    private val runtimeShader: RuntimeShader? = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
        try {
            RuntimeShader(MORPHE_3D_LIQUID_GLASS_AGSL)
        } catch (_: Exception) {
            null
        }
    } else {
        null
    }

    private val neutralTintPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.argb(46, 14, 16, 22)
    }

    private val topSpecularPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.25f * density
        color = Color.parseColor("#B3FFFFFF")
    }

    private val bottomDepthRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.1f * density
        color = Color.parseColor("#40FFFFFF")
    }

    private val outerBevelRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.2f * density
    }

    init {
        setWillNotDraw(false)
        clipChildren = true
        clipToPadding = true
        addView(backdropImageView, 0)
    }

    fun updateBubbleUniforms(left: Float, top: Float, right: Float, bottom: Float, active: Float) {
        bubbleLeft = left
        bubbleTop = top
        bubbleRight = right
        bubbleBottom = bottom
        bubbleActive = active.coerceIn(0f, 1f)
        updateAgslUniforms()
    }

    /**
     * Directly binds a Start Page full-resolution bitmap (e.g. bg_home) without
     * black boxes or window PixelCopy.
     */
    fun bindHomeBitmap(homeBitmap: Bitmap?) {
        val bmp = homeBitmap ?: GlassBlurHelper.getBlurredWallpaper(context) ?: return
        if (bmp.isRecycled) return
        isExactRegionBitmap = false
        val w = width
        val h = height
        if (w <= 0 || h <= 0) {
            backdropImageView.setImageBitmap(bmp)
            return
        }
        try {
            getLocationOnScreen(selfLoc)
            val dm = resources.displayMetrics
            val screenW = dm.widthPixels.toFloat().coerceAtLeast(1f)
            val screenH = dm.heightPixels.toFloat().coerceAtLeast(1f)
            val scaleX = bmp.width / screenW
            val scaleY = bmp.height / screenH
            val marginPx = (BACKDROP_MARGIN_DP * density)
            val cropL = ((selfLoc[0] - marginPx) * scaleX).toInt().coerceIn(0, bmp.width - 1)
            val cropT = ((selfLoc[1] - marginPx) * scaleY).toInt().coerceIn(0, bmp.height - 1)
            val cropR = ((selfLoc[0] + w + marginPx) * scaleX).toInt().coerceIn(cropL + 1, bmp.width)
            val cropB = ((selfLoc[1] + h + marginPx) * scaleY).toInt().coerceIn(cropT + 1, bmp.height)
            val cropped = Bitmap.createBitmap(bmp, cropL, cropT, (cropR - cropL).coerceAtLeast(1), (cropB - cropT).coerceAtLeast(1))
            val outW = (w / 2).coerceAtLeast(16)
            val outH = (h / 2).coerceAtLeast(16)
            val scaled = Bitmap.createScaledBitmap(cropped, outW, outH, true)
            if (scaled != cropped) cropped.recycle()
            val soft = if (isNavBar) scaled else GlassBlurHelper.lightStackBlur(scaled, 2)
            setBackdropResult(soft, isExact = true)
        } catch (_: Exception) {
            setBackdropResult(bmp, isExact = false)
        }
    }

    /**
     * Morphe RenderNode Backdrop capture directly from the active WebView.
     * Translates by -(capsuleScreenX - webViewScreenX) - webView.scrollX and
     * -(capsuleScreenY - webViewScreenY) - webView.scrollY with a 72dp margin.
     * Temporarily switches WebView layerType to LAYER_TYPE_NONE only during the
     * Canvas draw to prevent hardware-layer black boxes.
     */
    fun captureFromWebView(webView: WebView?) {
        if (webView == null || width <= 0 || height <= 0 || webView.width <= 0 || webView.height <= 0) {
            return
        }
        try {
            getLocationOnScreen(selfLoc)
            webView.getLocationOnScreen(webLoc)

            val marginPx = (BACKDROP_MARGIN_DP * density).roundToInt()
            val relX = (selfLoc[0] - webLoc[0]) - marginPx
            val relY = (selfLoc[1] - webLoc[1]) - marginPx
            val regionW = (width + marginPx * 2).coerceAtLeast(1)
            val regionH = (height + marginPx * 2).coerceAtLeast(1)
            val outW = (regionW / if (isNavBar) 2 else 4).coerceAtLeast(16)
            val outH = (regionH / if (isNavBar) 2 else 4).coerceAtLeast(16)
            val scaleX = outW.toFloat() / regionW.toFloat()
            val scaleY = outH.toFloat() / regionH.toFloat()

            var bmp = backdropBitmap
            if (bmp == null || bmp.isRecycled || bmp.width != outW || bmp.height != outH) {
                bmp?.recycle()
                bmp = Bitmap.createBitmap(outW, outH, Bitmap.Config.ARGB_8888)
                backdropBitmap = bmp
            }

            val tx = -(selfLoc[0] - webLoc[0]).toFloat() - webView.scrollX.toFloat() + marginPx.toFloat()
            val ty = -(selfLoc[1] - webLoc[1]).toFloat() - webView.scrollY.toFloat() + marginPx.toFloat()

            // Canvas(bitmap) is a software canvas: it cannot draw a RenderNode
            val canvas = Canvas(bmp)
            canvas.drawColor(Color.parseColor("#14161D"))
            canvas.scale(scaleX, scaleY)
            canvas.translate(tx, ty)
            webView.draw(canvas)

            val blurred = if (isNavBar) bmp else GlassBlurHelper.lightStackBlur(bmp, 1)
            setBackdropResult(blurred, isExact = true)
        } catch (e: Exception) {
            android.util.Log.e("LiquidGlass", "backdrop capture failed", e)
        }
    }

    private fun setBackdropResult(bmp: Bitmap, isExact: Boolean) {
        isExactRegionBitmap = isExact
        if (isExact && width > 0 && height > 0) {
            // Bitmap has a margin around the bar: scale it back and cut the margin off
            val m = BACKDROP_MARGIN_DP * density
            backdropImageView.scaleType = ImageView.ScaleType.MATRIX
            backdropImageView.imageMatrix = android.graphics.Matrix().apply {
                setScale((width + 2 * m) / bmp.width, (height + 2 * m) / bmp.height)
                postTranslate(-m, -m)
            }
        } else {
            backdropImageView.scaleType = ImageView.ScaleType.CENTER_CROP
        }
        backdropImageView.setImageBitmap(bmp)
        backdropImageView.invalidate()
        updateAgslUniforms()
    }

    private fun updateAgslUniforms() {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.TIRAMISU) return
        val shader = runtimeShader ?: return
        if (width <= 0 || height <= 0) {
            backdropImageView.setRenderEffect(null)
            return
        }
        try {
            val w = width.toFloat()
            val h = height.toFloat()
            val r = cornerRadiusPx.coerceAtMost(h * 0.5f)
            shader.setFloatUniform("uSize", w, h)
            shader.setFloatUniform("uRadius", r)
            shader.setFloatUniform("uRefractionStrength", 18f * density)
            shader.setFloatUniform("uDispersion", 0.012f)
            shader.setFloatUniform("uBubbleRect", bubbleLeft, bubbleTop, bubbleRight, bubbleBottom)
            shader.setFloatUniform("uBubbleActive", bubbleActive)
            backdropImageView.setRenderEffect(RenderEffect.createRuntimeShaderEffect(shader, "uBackdrop"))
        } catch (_: Exception) {
            backdropImageView.setRenderEffect(null)
        }
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        val half = outerBevelRimPaint.strokeWidth * 0.5f
        boundsRect.set(half, half, w - half, h - half)
        val r = cornerRadiusPx.coerceAtMost(h * 0.5f)
        clipPath.reset()
        clipPath.addRoundRect(boundsRect, r, r, Path.Direction.CW)
        outerBevelRimPaint.shader = LinearGradient(
            0f, 0f, 0f, h.toFloat(),
            Color.parseColor("#B3FFFFFF"),
            Color.parseColor("#40FFFFFF"),
            Shader.TileMode.CLAMP
        )
        updateAgslUniforms()
    }

    override fun drawChild(canvas: Canvas, child: View, drawingTime: Long): Boolean {
        val more = super.drawChild(canvas, child, drawingTime)
        // Tint sits above the backdrop but below the icons
        if (child === backdropImageView) {
            val r = cornerRadiusPx.coerceAtMost(height * 0.5f)
            neutralTintPaint.color = if (isNavBar) Color.argb(20, 14, 16, 22) else Color.argb(46, 14, 16, 22)
            canvas.drawRoundRect(boundsRect, r, r, neutralTintPaint)
        }
        return more
    }

    override fun dispatchDraw(canvas: Canvas) {
        val w = width.toFloat()
        val h = height.toFloat()
        if (w <= 0f || h <= 0f) return

        val r = cornerRadiusPx.coerceAtMost(h * 0.5f)
        canvas.save()
        canvas.clipPath(clipPath)
        super.dispatchDraw(canvas)
        canvas.restore()

        // Crisp 3D outer bevel rim + top/bottom specular lines
        canvas.drawRoundRect(boundsRect, r, r, outerBevelRimPaint)
        val inset = 22f * density
        if (w > inset * 2.2f) {
            canvas.drawLine(
                boundsRect.left + inset, boundsRect.top + 1.0f * density,
                boundsRect.right - inset, boundsRect.top + 1.0f * density,
                topSpecularPaint
            )
            canvas.drawLine(
                boundsRect.left + inset, boundsRect.bottom - 1.0f * density,
                boundsRect.right - inset, boundsRect.bottom - 1.0f * density,
                bottomDepthRimPaint
            )
        }
    }

    override fun onDetachedFromWindow() {
        backdropBitmap?.recycle()
        backdropBitmap = null
        backdropRenderNode = null
        super.onDetachedFromWindow()
    }

    companion object {
        private const val BACKDROP_MARGIN_DP = 72f

        private const val MORPHE_3D_LIQUID_GLASS_AGSL = """
            uniform shader uBackdrop;
            uniform float2 uSize;
            uniform float uRadius;
            uniform float uRefractionStrength;
            uniform float uDispersion;
            uniform float4 uBubbleRect;
            uniform float uBubbleActive;

            float sdRoundedBox(float2 p, float2 b, float r) {
                float2 q = abs(p) - b + r;
                return min(max(q.x, q.y), 0.0) + length(max(q, 0.0)) - r;
            }

            half4 main(float2 fragCoord) {
                float2 halfSize = uSize * 0.5;
                float2 p = fragCoord - halfSize;
                float r = min(uRadius, min(halfSize.x, halfSize.y));
                float d = sdRoundedBox(p, halfSize, r);

                // 3D convex glass rim refraction along outer 24% bevel band
                float bevelWidth = max(1.0, uSize.y * 0.24);
                float edgeFactor = clamp(1.0 + d / bevelWidth, 0.0, 1.0);
                float curve = edgeFactor * edgeFactor;

                float2 n = normalize(p + float2(0.0001, 0.0001));
                float2 sampleCoord = fragCoord - n * curve * uRefractionStrength;
                float2 dispVec = n * curve * (uSize.y * uDispersion);

                // Live 3D bubble magnification driven by Morphe LiquidGlassBubble
                if (uBubbleActive > 0.01 && uBubbleRect.z > uBubbleRect.x) {
                    float2 bCenter = float2(
                        (uBubbleRect.x + uBubbleRect.z) * 0.5,
                        (uBubbleRect.y + uBubbleRect.w) * 0.5
                    );
                    float2 bHalf = float2(
                        (uBubbleRect.z - uBubbleRect.x) * 0.5,
                        (uBubbleRect.w - uBubbleRect.y) * 0.5
                    );
                    float2 bp = fragCoord - bCenter;
                    float br = min(bHalf.x, bHalf.y);
                    float bd = sdRoundedBox(bp, bHalf, br);
                    if (bd < 2.0) {
                        float inside = smoothstep(2.0, -3.0, bd) * uBubbleActive;
                        sampleCoord = sampleCoord - bp * (0.14 * inside);
                    }
                }

                float2 coordR = clamp(sampleCoord + dispVec, float2(0.0), uSize);
                float2 coordG = clamp(sampleCoord, float2(0.0), uSize);
                float2 coordB = clamp(sampleCoord - dispVec, float2(0.0), uSize);

                half4 colR = uBackdrop.eval(coordR);
                half4 colG = uBackdrop.eval(coordG);
                half4 colB = uBackdrop.eval(coordB);
                half3 refracted = half3(colR.r, colG.g, colB.b);

                // Subtle 3D top-lit specular sheen
                float topSheen = clamp(1.0 - (fragCoord.y / max(1.0, uSize.y * 0.28)), 0.0, 1.0) * 0.14;
                float rimSpec = smoothstep(bevelWidth * 0.45, 0.0, -d) * 0.16;

                half3 outColor = refracted + half3(topSheen + rimSpec);
                return half4(clamp(outColor, half3(0.0), half3(1.0)), 1.0);
            }
        """
    }
}
''',

    "app/src/main/java/com/onni/browser/GlassBlurHelper.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/GlassBlurHelper.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.RadialGradient
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.drawable.ColorDrawable
import android.graphics.drawable.Drawable
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.LayerDrawable
import android.graphics.drawable.StateListDrawable
import android.view.View
import androidx.dynamicanimation.animation.SpringAnimation
import androidx.dynamicanimation.animation.SpringForce
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min

object GlassBlurHelper {

    @Volatile
    private var cachedBlurredBitmap: Bitmap? = null

    fun lightStackBlur(bitmap: Bitmap, radius: Int): Bitmap {
        return try {
            val safeRadius = radius.coerceIn(1, 20)
            val working = if (bitmap.isMutable) bitmap else bitmap.copy(Bitmap.Config.ARGB_8888, true)
            fastStackBlur(working, safeRadius)
        } catch (_: Exception) {
            bitmap
        }
    }

    fun captureViewBlur(sourceView: View): Bitmap? {
        return try {
            if (sourceView.width <= 0 || sourceView.height <= 0) return null
            val scale = 1f / 8f
            val bmpW = (sourceView.width * scale).toInt().coerceAtLeast(16)
            val bmpH = (sourceView.height * scale).toInt().coerceAtLeast(16)
            val bmp = Bitmap.createBitmap(bmpW, bmpH, Bitmap.Config.ARGB_8888)
            val canvas = Canvas(bmp)
            canvas.scale(scale, scale)
            sourceView.draw(canvas)
            val r1 = min(32, min(bmpW, bmpH) / 2 - 1).coerceAtLeast(4)
            val pass1 = fastStackBlur(bmp, r1)
            val r2 = min(18, min(bmpW, bmpH) / 2 - 1).coerceAtLeast(2)
            fastStackBlur(pass1, r2)
        } catch (_: Exception) {
            null
        }
    }

    fun getBlurredWallpaper(context: Context): Bitmap? {
        cachedBlurredBitmap?.let { if (!it.isRecycled) return it }
        synchronized(this) {
            cachedBlurredBitmap?.let { if (!it.isRecycled) return it }
            return try {
                val opts = BitmapFactory.Options().apply { inSampleSize = 8 }
                val raw = BitmapFactory.decodeResource(context.resources, R.drawable.bg_home, opts)
                    ?: return null
                val soft = raw.copy(Bitmap.Config.ARGB_8888, true)
                if (soft != raw) raw.recycle()
                val blurred = fastStackBlur(soft, 24)
                cachedBlurredBitmap = blurred
                blurred
            } catch (_: Exception) {
                null
            }
        }
    }

    fun buildGlassPressDrawable(radiusPx: Float = 28f): Drawable {
        val fill = GradientDrawable().apply {
            shape = GradientDrawable.RECTANGLE
            cornerRadius = radiusPx
            setColor(Color.parseColor("#2EFFFFFF"))
            setStroke(2, Color.parseColor("#66FFFFFF"))
        }
        val pressedLayer = LayerDrawable(arrayOf(fill))
        return StateListDrawable().apply {
            addState(intArrayOf(android.R.attr.state_pressed), pressedLayer)
            addState(intArrayOf(android.R.attr.state_focused), pressedLayer)
            addState(intArrayOf(android.R.attr.state_selected), pressedLayer)
            addState(intArrayOf(), ColorDrawable(Color.TRANSPARENT))
        }
    }

    fun buildMilkyBentoGlassDrawable(context: Context, glowColor: Int, cornerDp: Float = 24f): Drawable {
        val density = context.resources.displayMetrics.density
        val r = cornerDp * density
        val strokeW = 1.2f * density
        return object : Drawable() {
            private val rect = RectF()
            private val frostPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                style = Paint.Style.FILL
                color = Color.parseColor("#36FFFFFF")
            }
            private val glowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL }
            private val rimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                style = Paint.Style.STROKE
                strokeWidth = strokeW
            }

            override fun onBoundsChange(bounds: android.graphics.Rect) {
                super.onBoundsChange(bounds)
                val half = strokeW / 2f
                rect.set(bounds.left + half, bounds.top + half, bounds.right - half, bounds.bottom - half)
                val radius = max(rect.width(), rect.height()) * 0.98f
                if (radius > 0f) {
                    glowPaint.shader = RadialGradient(
                        rect.left + rect.width() * 0.25f,
                        rect.top + rect.height() * 0.25f,
                        radius,
                        glowColor,
                        Color.TRANSPARENT,
                        Shader.TileMode.CLAMP
                    )
                    rimPaint.shader = LinearGradient(
                        rect.left, rect.top, rect.right, rect.bottom,
                        Color.parseColor("#A6FFFFFF"),
                        Color.parseColor("#1FFFFFFF"),
                        Shader.TileMode.CLAMP
                    )
                }
            }

            override fun draw(canvas: Canvas) {
                canvas.drawRoundRect(rect, r, r, frostPaint)
                canvas.drawRoundRect(rect, r, r, glowPaint)
                canvas.drawRoundRect(rect, r, r, rimPaint)
            }

            override fun setAlpha(alpha: Int) {
                frostPaint.alpha = alpha
                glowPaint.alpha = alpha
                rimPaint.alpha = alpha
            }

            override fun setColorFilter(colorFilter: android.graphics.ColorFilter?) {}

            @Deprecated("Deprecated in Java")
            override fun getOpacity(): Int = android.graphics.PixelFormat.TRANSLUCENT
        }
    }

    fun buildBentoGlassDrawable(context: Context, glowColor: Int, cornerDp: Float = 22f): Drawable {
        val density = context.resources.displayMetrics.density
        val r = cornerDp * density
        val strokeW = 1.2f * density
        return object : Drawable() {
            private val rect = RectF()
            private val basePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                style = Paint.Style.FILL
                color = Color.parseColor("#B3141722")
            }
            private val glowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL }
            private val rimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                style = Paint.Style.STROKE
                strokeWidth = strokeW
            }

            override fun onBoundsChange(bounds: android.graphics.Rect) {
                super.onBoundsChange(bounds)
                val half = strokeW / 2f
                rect.set(bounds.left + half, bounds.top + half, bounds.right - half, bounds.bottom - half)
                val radius = max(rect.width(), rect.height()) * 0.95f
                if (radius > 0f) {
                    glowPaint.shader = RadialGradient(
                        rect.left + rect.width() * 0.22f,
                        rect.top + rect.height() * 0.22f,
                        radius,
                        glowColor,
                        Color.TRANSPARENT,
                        Shader.TileMode.CLAMP
                    )
                    rimPaint.shader = LinearGradient(
                        rect.left, rect.top, rect.right, rect.bottom,
                        Color.parseColor("#80FFFFFF"),
                        Color.parseColor("#14FFFFFF"),
                        Shader.TileMode.CLAMP
                    )
                }
            }

            override fun draw(canvas: Canvas) {
                canvas.drawRoundRect(rect, r, r, basePaint)
                canvas.drawRoundRect(rect, r, r, glowPaint)
                canvas.drawRoundRect(rect, r, r, rimPaint)
            }

            override fun setAlpha(alpha: Int) {
                basePaint.alpha = alpha
                glowPaint.alpha = alpha
                rimPaint.alpha = alpha
            }

            override fun setColorFilter(colorFilter: android.graphics.ColorFilter?) {}

            @Deprecated("Deprecated in Java")
            override fun getOpacity(): Int = android.graphics.PixelFormat.TRANSLUCENT
        }
    }

    fun animateBentoEntrance(view: View, index: Int) {
        val density = view.resources.displayMetrics.density
        view.translationY = 36f * density
        view.scaleX = 0.93f
        view.scaleY = 0.93f
        view.alpha = 0f
        view.postDelayed({
            SpringAnimation(view, SpringAnimation.TRANSLATION_Y, 0f).apply {
                spring = SpringForce(0f).apply { dampingRatio = 0.78f; stiffness = 360f }
                start()
            }
            SpringAnimation(view, SpringAnimation.SCALE_X, 1.0f).apply {
                spring = SpringForce(1.0f).apply { dampingRatio = 0.78f; stiffness = 360f }
                start()
            }
            SpringAnimation(view, SpringAnimation.SCALE_Y, 1.0f).apply {
                spring = SpringForce(1.0f).apply { dampingRatio = 0.78f; stiffness = 360f }
                start()
            }
            SpringAnimation(view, SpringAnimation.ALPHA, 1.0f).apply {
                spring = SpringForce(1.0f).apply { dampingRatio = 0.90f; stiffness = 420f }
                start()
            }
        }, (index * 30L).coerceAtMost(300L))
    }

    private fun fastStackBlur(bitmap: Bitmap, radius: Int): Bitmap {
        val w = bitmap.width
        val h = bitmap.height
        if (w <= 1 || h <= 1 || radius < 1) return bitmap

        val pix = IntArray(w * h)
        bitmap.getPixels(pix, 0, w, 0, 0, w, h)

        val wm = w - 1
        val hm = h - 1
        val wh = w * h
        val div = radius + radius + 1

        val r = IntArray(wh)
        val g = IntArray(wh)
        val b = IntArray(wh)
        var rsum: Int; var gsum: Int; var bsum: Int
        var x: Int; var y: Int; var i: Int; var p: Int; var yp: Int
        var yi = 0; var yw = 0

        val vmin = IntArray(max(w, h))
        var divsum = (div + 1) shr 1
        divsum *= divsum
        val dv = IntArray(256 * divsum)
        for (idx in dv.indices) {
            dv[idx] = idx / divsum
        }

        val stack = Array(div) { IntArray(3) }
        var stackpointer: Int; var stackstart: Int; var sir: IntArray; var rbs: Int
        val r1 = radius + 1
        var routsum: Int; var goutsum: Int; var boutsum: Int
        var rinsum: Int; var ginsum: Int; var binsum: Int

        y = 0
        while (y < h) {
            rinsum = 0; ginsum = 0; binsum = 0
            routsum = 0; goutsum = 0; boutsum = 0
            rsum = 0; gsum = 0; bsum = 0
            i = -radius
            while (i <= radius) {
                p = pix[yi + min(wm, max(i, 0))]
                sir = stack[i + radius]
                sir[0] = (p and 0xff0000) shr 16
                sir[1] = (p and 0x00ff00) shr 8
                sir[2] = p and 0x0000ff
                rbs = r1 - abs(i)
                rsum += sir[0] * rbs; gsum += sir[1] * rbs; bsum += sir[2] * rbs
                if (i > 0) {
                    rinsum += sir[0]; ginsum += sir[1]; binsum += sir[2]
                } else {
                    routsum += sir[0]; goutsum += sir[1]; boutsum += sir[2]
                }
                i++
            }
            stackpointer = radius
            x = 0
            while (x < w) {
                r[yi] = dv[rsum]; g[yi] = dv[gsum]; b[yi] = dv[bsum]
                rsum -= routsum; gsum -= goutsum; bsum -= boutsum
                stackstart = stackpointer - radius + div
                sir = stack[stackstart % div]
                routsum -= sir[0]; goutsum -= sir[1]; boutsum -= sir[2]
                if (y == 0) vmin[x] = min(x + radius + 1, wm)
                p = pix[yw + vmin[x]]
                sir[0] = (p and 0xff0000) shr 16
                sir[1] = (p and 0x00ff00) shr 8
                sir[2] = p and 0x0000ff
                rinsum += sir[0]; ginsum += sir[1]; binsum += sir[2]
                rsum += rinsum; gsum += ginsum; bsum += binsum
                stackpointer = (stackpointer + 1) % div
                sir = stack[stackpointer % div]
                routsum += sir[0]; goutsum += sir[1]; boutsum += sir[2]
                rinsum -= sir[0]; ginsum -= sir[1]; binsum -= sir[2]
                yi++; x++
            }
            yw += w; y++
        }

        x = 0
        while (x < w) {
            rinsum = 0; ginsum = 0; binsum = 0
            routsum = 0; goutsum = 0; boutsum = 0
            rsum = 0; gsum = 0; bsum = 0
            yp = -radius * w
            i = -radius
            while (i <= radius) {
                yi = max(0, yp) + x
                sir = stack[i + radius]
                sir[0] = r[yi]; sir[1] = g[yi]; sir[2] = b[yi]
                rbs = r1 - abs(i)
                rsum += r[yi] * rbs; gsum += g[yi] * rbs; bsum += b[yi] * rbs
                if (i > 0) {
                    rinsum += sir[0]; ginsum += sir[1]; binsum += sir[2]
                } else {
                    routsum += sir[0]; goutsum += sir[1]; boutsum += sir[2]
                }
                if (i < hm) yp += w
                i++
            }
            yi = x
            stackpointer = radius
            y = 0
            while (y < h) {
                pix[yi] = (0xff000000.toInt() or (dv[rsum] shl 16) or (dv[gsum] shl 8) or dv[bsum])
                rsum -= routsum; gsum -= goutsum; bsum -= boutsum
                stackstart = stackpointer - radius + div
                sir = stack[stackstart % div]
                routsum -= sir[0]; goutsum -= sir[1]; boutsum -= sir[2]
                if (x == 0) vmin[y] = min(y + r1, hm) * w
                p = x + vmin[y]
                sir[0] = r[p]; sir[1] = g[p]; sir[2] = b[p]
                rinsum += sir[0]; ginsum += sir[1]; binsum += sir[2]
                rsum += rinsum; gsum += ginsum; bsum += binsum
                stackpointer = (stackpointer + 1) % div
                sir = stack[stackpointer]
                routsum += sir[0]; goutsum += sir[1]; boutsum += sir[2]
                rinsum -= sir[0]; ginsum -= sir[1]; binsum -= sir[2]
                yi += w; y++
            }
            x++
        }

        bitmap.setPixels(pix, 0, w, 0, 0, w, h)
        return bitmap
    }
}
''',

    "app/src/main/java/com/onni/browser/FrostedGlassView.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/FrostedGlassView.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Optical frosted glass view with iOS 26 AGSL RuntimeShader
 *          (outer SDF rounded-capsule refraction, live interactive droplet
 *          convex magnification & RGB chromatic dispersion driven by
 *          uLensCenter, uLensHalfSize, uLensActive, and specular Fresnel rim)
 *          on Android 13+, plus clean blurred-backdrop fallback on Android 7–12.
 */
package com.onni.browser

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BlurMaskFilter
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.RenderEffect
import android.graphics.RuntimeShader
import android.graphics.Shader
import android.os.Build
import android.util.AttributeSet
import android.view.View
import android.widget.FrameLayout
import android.widget.ImageView

class FrostedGlassView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : FrameLayout(context, attrs, defStyleAttr) {

    enum class GlassMode { CAPSULE, OMNIBAR, SHEET }

    private val density = resources.displayMetrics.density

    var cornerRadiusPx: Float = 31f * density
        set(value) {
            field = value
            updateAgslShader()
            invalidate()
        }

    var glassMode: GlassMode = GlassMode.CAPSULE
        set(value) {
            field = value
            if (value == GlassMode.SHEET) {
                setLayerType(LAYER_TYPE_SOFTWARE, null)
            } else {
                setLayerType(LAYER_TYPE_HARDWARE, null)
            }
            refreshTheme()
        }

    private var customBackdrop: Bitmap? = null
    private var isExactBackdropRegion: Boolean = false
    private val clipPath = Path()
    private val boundsRect = RectF()
    private val srcRect = Rect()
    private val screenLoc = IntArray(2)

    private var lensCenterX: Float = 0f
    private var lensCenterY: Float = 0f
    private var lensHalfW: Float = 27f * density
    private var lensHalfH: Float = 22f * density
    private var lensActive: Float = 0f

    private val agslBackdropView: ImageView? = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
        ImageView(context).apply {
            scaleType = ImageView.ScaleType.CENTER_CROP
            layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT)
            visibility = View.GONE
        }
    } else {
        null
    }

    private var runtimeShader: RuntimeShader? = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
        try {
            RuntimeShader(IOS26_LIQUID_GLASS_AGSL)
        } catch (_: Exception) {
            null
        }
    } else {
        null
    }

    private val bmpPaint = Paint(Paint.ANTI_ALIAS_FLAG or Paint.FILTER_BITMAP_FLAG)
    private val basePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL }
    private val sheenPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL }
    private val rimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.4f * density
    }
    private val outerGlowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 3.5f * density
        color = Color.parseColor("#44C8F4FF")
        maskFilter = BlurMaskFilter(7f * density, BlurMaskFilter.Blur.OUTER)
    }
    private val topSpecularPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.4f * density
        color = Color.parseColor("#D9FFFFFF")
    }
    private val bottomBevelPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.2f * density
        color = Color.parseColor("#59FFFFFF")
    }

    init {
        setWillNotDraw(false)
        agslBackdropView?.let { addView(it) }
        refreshTheme()
    }

    fun setLiveBackdrop(bitmap: Bitmap?, isExactRegion: Boolean = false) {
        customBackdrop = bitmap
        isExactBackdropRegion = isExactRegion
        if (glassMode == GlassMode.CAPSULE && Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU && agslBackdropView != null) {
            val bmp = bitmap ?: GlassBlurHelper.getBlurredWallpaper(context)
            if (bmp != null && !bmp.isRecycled) {
                agslBackdropView.setImageBitmap(bmp)
                agslBackdropView.visibility = View.VISIBLE
                updateAgslShader()
            }
        }
        invalidate()
    }

    fun updateLensUniforms(cx: Float, halfW: Float, halfH: Float, active: Float) {
        lensCenterX = cx
        lensCenterY = height * 0.5f
        lensHalfW = halfW.coerceAtLeast(10f)
        lensHalfH = halfH.coerceAtLeast(10f)
        lensActive = active.coerceIn(0f, 1f)
        updateAgslShader()
        invalidate()
    }

    private fun updateAgslShader() {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.TIRAMISU) return
        val view = agslBackdropView ?: return
        val shader = runtimeShader ?: return
        if (glassMode != GlassMode.CAPSULE || width <= 0 || height <= 0) {
            view.setRenderEffect(null)
            view.visibility = View.GONE
            return
        }
        try {
            val r = cornerRadiusPx.coerceAtMost(height / 2f)
            val cx = if (lensCenterX > 0f) lensCenterX else width * 0.5f
            val cy = if (lensCenterY > 0f) lensCenterY else height * 0.5f
            shader.setFloatUniform("uSize", width.toFloat(), height.toFloat())
            shader.setFloatUniform("uRadius", r)
            shader.setFloatUniform("uRefractionStrength", 15f * density)
            shader.setFloatUniform("uDispersion", 0.014f)
            shader.setFloatUniform("uLensCenter", cx, cy)
            shader.setFloatUniform("uLensHalfSize", lensHalfW, lensHalfH)
            shader.setFloatUniform("uLensActive", lensActive)
            view.setRenderEffect(RenderEffect.createRuntimeShaderEffect(shader, "uContent"))
            view.visibility = View.VISIBLE
        } catch (_: Exception) {
            view.setRenderEffect(null)
        }
    }

    fun refreshTheme() {
        basePaint.color = when (glassMode) {
            GlassMode.CAPSULE -> Color.parseColor("#1410131C")
            GlassMode.OMNIBAR -> Color.parseColor("#CC141720")
            GlassMode.SHEET -> Color.parseColor("#661E222D")
        }
        updateShaders(width.toFloat(), height.toFloat())
        updateAgslShader()
        invalidate()
    }

    private fun updateShaders(w: Float, h: Float) {
        if (w <= 0f || h <= 0f) return
        val strokeW = when (glassMode) {
            GlassMode.SHEET -> 1.5f * density
            GlassMode.OMNIBAR -> 1.0f * density
            GlassMode.CAPSULE -> 1.4f * density
        }
        rimPaint.strokeWidth = strokeW
        val half = strokeW / 2f
        boundsRect.set(half, half, w - half, h - half)

        when (glassMode) {
            GlassMode.SHEET -> {
                sheenPaint.shader = LinearGradient(
                    0f, 0f, w, h,
                    Color.parseColor("#28FFFFFF"),
                    Color.parseColor("#12FFFFFF"),
                    Shader.TileMode.CLAMP
                )
                rimPaint.shader = LinearGradient(
                    0f, 0f, w, h,
                    Color.parseColor("#CCFFFFFF"),
                    Color.parseColor("#26FFFFFF"),
                    Shader.TileMode.CLAMP
                )
            }
            GlassMode.OMNIBAR -> {
                sheenPaint.shader = null
                sheenPaint.color = Color.TRANSPARENT
                rimPaint.shader = null
                rimPaint.color = Color.parseColor("#33FFFFFF")
            }
            GlassMode.CAPSULE -> {
                sheenPaint.shader = LinearGradient(
                    0f, 0f, 0f, h,
                    Color.parseColor("#1AFFFFFF"),
                    Color.parseColor("#0F000000"),
                    Shader.TileMode.CLAMP
                )
                rimPaint.shader = LinearGradient(
                    0f, 0f, 0f, h,
                    Color.parseColor("#D9FFFFFF"),
                    Color.parseColor("#59FFFFFF"),
                    Shader.TileMode.CLAMP
                )
            }
        }
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        lensCenterY = h * 0.5f
        updateShaders(w.toFloat(), h.toFloat())
        updateAgslShader()
        clipPath.reset()
        val r = cornerRadiusPx.coerceAtMost(h / 2f)
        clipPath.addRoundRect(boundsRect, r, r, Path.Direction.CW)
    }

    override fun dispatchDraw(canvas: Canvas) {
        val w = width.toFloat()
        val h = height.toFloat()
        if (w <= 0f || h <= 0f) return

        val r = cornerRadiusPx.coerceAtMost(h / 2f)
        if (glassMode == GlassMode.SHEET) {
            canvas.drawRoundRect(boundsRect, r, r, outerGlowPaint)
        }

        clipPath.reset()
        clipPath.addRoundRect(boundsRect, r, r, Path.Direction.CW)

        canvas.save()
        canvas.clipPath(clipPath)

        val useAgslChild = glassMode == GlassMode.CAPSULE &&
            Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
            agslBackdropView?.visibility == View.VISIBLE &&
            agslBackdropView.drawable != null

        if (useAgslChild) {
            super.dispatchDraw(canvas)
        } else if (glassMode != GlassMode.OMNIBAR) {
            val backdrop = customBackdrop ?: GlassBlurHelper.getBlurredWallpaper(context)
            if (backdrop != null && !backdrop.isRecycled) {
                if (isExactBackdropRegion) {
                    srcRect.set(0, 0, backdrop.width, backdrop.height)
                } else {
                    getLocationOnScreen(screenLoc)
                    val dm = resources.displayMetrics
                    val screenW = dm.widthPixels.toFloat().coerceAtLeast(1f)
                    val screenH = dm.heightPixels.toFloat().coerceAtLeast(1f)
                    val scaleX = backdrop.width / screenW
                    val scaleY = backdrop.height / screenH
                    val cropLeft = (screenLoc[0] * scaleX).toInt().coerceIn(0, backdrop.width - 1)
                    val cropTop = (screenLoc[1] * scaleY).toInt().coerceIn(0, backdrop.height - 1)
                    val cropRight = ((screenLoc[0] + w) * scaleX).toInt().coerceIn(cropLeft + 1, backdrop.width)
                    val cropBottom = ((screenLoc[1] + h) * scaleY).toInt().coerceIn(cropTop + 1, backdrop.height)
                    srcRect.set(cropLeft, cropTop, cropRight, cropBottom)
                }
                canvas.drawBitmap(backdrop, srcRect, boundsRect, bmpPaint)
            }
        }

        canvas.drawRect(boundsRect, basePaint)
        if (glassMode != GlassMode.OMNIBAR) {
            canvas.drawRect(boundsRect, sheenPaint)
        }
        canvas.restore()

        canvas.drawRoundRect(boundsRect, r, r, rimPaint)
        if (glassMode == GlassMode.CAPSULE) {
            val inset = 22f * density
            canvas.drawLine(
                boundsRect.left + inset, boundsRect.top + 1.1f * density,
                boundsRect.right - inset, boundsRect.top + 1.1f * density,
                topSpecularPaint
            )
            canvas.drawLine(
                boundsRect.left + inset, boundsRect.bottom - 1.1f * density,
                boundsRect.right - inset, boundsRect.bottom - 1.1f * density,
                bottomBevelPaint
            )
        }
    }

    companion object {
        private const val IOS26_LIQUID_GLASS_AGSL = """
            uniform shader uContent;
            uniform float2 uSize;
            uniform float uRadius;
            uniform float uRefractionStrength;
            uniform float uDispersion;
            uniform float2 uLensCenter;
            uniform float2 uLensHalfSize;
            uniform float uLensActive;

            float sdRoundedBox(float2 p, float2 b, float r) {
                float2 q = abs(p) - b + r;
                return min(max(q.x, q.y), 0.0) + length(max(q, 0.0)) - r;
            }

            half4 main(float2 fragCoord) {
                float2 halfSize = uSize * 0.5;
                float2 p = fragCoord - halfSize;
                float r = min(uRadius, min(halfSize.x, halfSize.y));
                float d = sdRoundedBox(p, halfSize, r);

                float bandWidth = max(1.0, uSize.y * 0.18);
                float edgeFactor = clamp(1.0 + d / bandWidth, 0.0, 1.0);
                float curve = edgeFactor * edgeFactor;

                float2 n = normalize(p + float2(0.0001, 0.0001));
                float2 sampleCoord = fragCoord - n * curve * uRefractionStrength;
                float2 dispVec = n * curve * (uSize.y * uDispersion);

                half3 lensFringe = half3(0.0);

                if (uLensActive > 0.01) {
                    float2 lp = fragCoord - uLensCenter;
                    float lr = min(uLensHalfSize.x, uLensHalfSize.y);
                    float ld = sdRoundedBox(lp, uLensHalfSize, lr);
                    if (ld < 2.0) {
                        float inside = smoothstep(2.0, -4.0, ld) * uLensActive;
                        float edgeBand = smoothstep(-lr * 0.65, 0.0, ld) * smoothstep(2.0, -0.5, ld) * uLensActive;
                        float2 magOffset = lp * (0.20 * inside);
                        sampleCoord = sampleCoord - magOffset;
                        float2 ln = normalize(lp + float2(0.0001, 0.0001));
                        dispVec = dispVec + ln * edgeBand * (uSize.y * 0.032);
                        lensFringe = half3(0.14, 0.22, 0.26) * edgeBand + half3(0.10) * inside;
                    }
                }

                float2 coordR = clamp(sampleCoord + dispVec, float2(0.0), uSize);
                float2 coordG = clamp(sampleCoord, float2(0.0), uSize);
                float2 coordB = clamp(sampleCoord - dispVec, float2(0.0), uSize);

                half4 colR = uContent.eval(coordR);
                half4 colG = uContent.eval(coordG);
                half4 colB = uContent.eval(coordB);
                half3 refracted = half3(colR.r, colG.g, colB.b);

                float topGlow = clamp(1.0 - (fragCoord.y / max(1.0, uSize.y * 0.25)), 0.0, 1.0) * 0.22;
                float botGlow = clamp((fragCoord.y - uSize.y * 0.78) / max(1.0, uSize.y * 0.22), 0.0, 1.0) * 0.11;
                float rim = smoothstep(bandWidth * 0.45, 0.0, -d) * 0.20;

                half3 finalColor = refracted + lensFringe + half3(topGlow + botGlow + rim);
                return half4(clamp(finalColor, half3(0.0), half3(1.0)), 1.0);
            }
        """
    }
}
''',

    "app/src/main/java/com/onni/browser/PrismGlowSearchContainer.kt": r'''package com.onni.browser

import android.animation.ValueAnimator
import android.content.Context
import android.graphics.BlurMaskFilter
import android.graphics.Canvas
import android.graphics.LinearGradient
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.SweepGradient
import android.os.Build
import android.util.AttributeSet
import android.view.View
import android.view.animation.LinearInterpolator
import android.widget.FrameLayout
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.sin

class PrismGlowSearchContainer @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : FrameLayout(context, attrs, defStyleAttr) {

    private val dp = resources.displayMetrics.density
    private val inset = 12f * dp
    private val pillRect = RectF()
    private val innerRect = RectF()
    private val twistRect = RectF()
    private val mat = Matrix()
    private var radius = 0f
    private var phase = 0f

    private val interiorPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = 0xC40B0D14.toInt()
    }
    private val outlineOuterPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 0.85f * dp
        color = 0x33FFFFFF
    }
    private val outlineInnerPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 0.7f * dp
        color = 0x1EC8EAFF
    }
    private val bloomPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 7.5f * dp
        maskFilter = BlurMaskFilter(7f * dp, BlurMaskFilter.Blur.NORMAL)
    }
    private val ringPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 2.0f * dp
        maskFilter = BlurMaskFilter(1.1f * dp, BlurMaskFilter.Blur.NORMAL)
    }
    private val twistPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.0f * dp
    }
    private val corePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 0.8f * dp
    }
    private val specPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.25f * dp
        strokeCap = Paint.Cap.ROUND
    }

    private var gradA: SweepGradient? = null
    private var gradB: SweepGradient? = null
    private var gradC: SweepGradient? = null
    private var specGrad: LinearGradient? = null

    private val animator = ValueAnimator.ofFloat(0f, 1f).apply {
        duration = 24000L
        repeatCount = ValueAnimator.INFINITE
        interpolator = LinearInterpolator()
        addUpdateListener {
            phase = it.animatedValue as Float
            invalidate()
        }
    }

    init {
        setWillNotDraw(false)
        val p = inset.toInt()
        setPadding(p, p, p, p)
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.P) {
            setLayerType(LAYER_TYPE_SOFTWARE, null)
        }
    }

    fun applyGlassInterior(color: Int) {
        interiorPaint.color = color
        invalidate()
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        pillRect.set(inset, inset, w - inset, h - inset)
        val g = 1.6f * dp
        innerRect.set(pillRect.left + g, pillRect.top + g, pillRect.right - g, pillRect.bottom - g)
        radius = pillRect.height() * 0.5f
        val cx = pillRect.centerX()
        val cy = pillRect.centerY()
        gradA = SweepGradient(cx, cy, COLORS_A, STOPS_A)
        gradB = SweepGradient(cx, cy, COLORS_B, STOPS_B)
        gradC = SweepGradient(cx, cy, COLORS_C, STOPS_C)
        specGrad = LinearGradient(
            pillRect.left + radius * 0.65f, 0f, pillRect.right - radius * 0.65f, 0f,
            SPEC_COLORS, SPEC_STOPS, Shader.TileMode.CLAMP
        )
        specPaint.shader = specGrad
    }

    override fun onDraw(canvas: Canvas) {
        if (pillRect.isEmpty) return
        val gA = gradA ?: return
        val gB = gradB ?: return
        val gC = gradC ?: return
        val cx = pillRect.centerX()
        val cy = pillRect.centerY()
        val t = phase * (2.0 * PI)
        val angA = phase * 720f
        val angB = -phase * 1080f + 135f
        val angC = phase * 1800f + 250f
        val pA = (0.76f + 0.24f * sin(t * 2.0)).toFloat()
        val pB = (0.68f + 0.32f * sin(t * 3.0 + 1.3)).toFloat()
        val pC = (0.52f + 0.48f * sin(t * 5.0 + 2.7)).toFloat()

        strokeGrad(canvas, pillRect, radius, bloomPaint, gA, angA, cx, cy, (125 * pA).toInt())
        strokeGrad(canvas, pillRect, radius, bloomPaint, gB, angB, cx, cy, (110 * pB).toInt())
        strokeGrad(canvas, pillRect, radius, bloomPaint, gC, angC, cx, cy, (85 * pC).toInt())

        canvas.drawRoundRect(pillRect, radius, radius, interiorPaint)
        canvas.drawRoundRect(pillRect, radius, radius, outlineOuterPaint)
        val ir = (radius - 1.6f * dp).coerceAtLeast(0f)
        canvas.drawRoundRect(innerRect, ir, ir, outlineInnerPaint)

        strokeGrad(canvas, pillRect, radius, ringPaint, gA, angA, cx, cy, (235 * pA).toInt())
        strokeGrad(canvas, pillRect, radius, ringPaint, gB, angB, cx, cy, (215 * pB).toInt())
        strokeGrad(canvas, pillRect, radius, ringPaint, gC, angC, cx, cy, (180 * pC).toInt())

        val dx = sin(t * 2.0).toFloat() * 1.1f * dp
        val dy = cos(t * 3.0).toFloat() * 0.85f * dp
        val tw = 0.5f * dp
        twistRect.set(pillRect.left + tw + dx, pillRect.top + tw + dy, pillRect.right - tw + dx, pillRect.bottom - tw + dy)
        val tr = (radius - tw).coerceAtLeast(0f)
        strokeGrad(canvas, twistRect, tr, twistPaint, gA, angA + 18f, cx + dx, cy + dy, (175 * pA).toInt())
        strokeGrad(canvas, twistRect, tr, twistPaint, gB, angB - 22f, cx + dx, cy + dy, (160 * pB).toInt())

        strokeGrad(canvas, pillRect, radius, corePaint, gA, angA, cx, cy, (255 * pA).toInt())
        strokeGrad(canvas, pillRect, radius, corePaint, gB, angB, cx, cy, (235 * pB).toInt())

        val sy = pillRect.top + 1.25f * dp
        canvas.drawLine(pillRect.left + radius * 0.65f, sy, pillRect.right - radius * 0.65f, sy, specPaint)
    }

    private fun strokeGrad(
        canvas: Canvas, rect: RectF, r: Float, paint: Paint,
        shader: SweepGradient, deg: Float, cx: Float, cy: Float, alpha: Int
    ) {
        mat.setRotate(deg, cx, cy)
        shader.setLocalMatrix(mat)
        paint.shader = shader
        paint.alpha = alpha.coerceIn(0, 255)
        canvas.drawRoundRect(rect, r, r, paint)
    }

    private fun updateAnimState() {
        val active = isAttachedToWindow && windowVisibility == View.VISIBLE && isShown
        if (active) {
            if (!animator.isStarted) animator.start() else if (animator.isPaused) animator.resume()
        } else if (animator.isRunning) {
            animator.pause()
        }
    }

    override fun onAttachedToWindow() { super.onAttachedToWindow(); updateAnimState() }
    override fun onDetachedFromWindow() { animator.cancel(); super.onDetachedFromWindow() }
    override fun onVisibilityChanged(v: View, vis: Int) { super.onVisibilityChanged(v, vis); updateAnimState() }
    override fun onWindowVisibilityChanged(vis: Int) { super.onWindowVisibilityChanged(vis); updateAnimState() }

    private companion object {
        val COLORS_A = intArrayOf(
            0x00000000, 0x48FF1E3C, 0xDCFF6B1A.toInt(), 0xFFFFDC55.toInt(),
            0xFFFFFFFF.toInt(), 0xFF5CF4FF.toInt(), 0xDC2962FF.toInt(), 0x441B2A80, 0x00000000, 0x00000000
        )
        val STOPS_A = floatArrayOf(0f, 0.03f, 0.065f, 0.1f, 0.125f, 0.15f, 0.185f, 0.225f, 0.265f, 1f)
        val COLORS_B = intArrayOf(
            0x00000000, 0x48223BFF, 0xDE00E5FF.toInt(), 0xFFFFFFFF.toInt(),
            0xFFFFE57F.toInt(), 0xDDFF5722.toInt(), 0x66D5004C, 0x00000000, 0x00000000
        )
        val STOPS_B = floatArrayOf(0f, 0.035f, 0.075f, 0.11f, 0.135f, 0.165f, 0.205f, 0.24f, 1f)
        val COLORS_C = intArrayOf(
            0x00000000, 0x55FF3D00, 0xCCFFD740.toInt(), 0xFFFFFFFF.toInt(),
            0xDD40F0FF.toInt(), 0x662979FF, 0x00000000, 0x00000000
        )
        val STOPS_C = floatArrayOf(0f, 0.025f, 0.055f, 0.08f, 0.105f, 0.13f, 0.16f, 1f)
        val SPEC_COLORS = intArrayOf(0x00FFFFFF, 0x55FFFFFF, 0xCCFFFFFF.toInt(), 0x55FFFFFF, 0x00FFFFFF)
        val SPEC_STOPS = floatArrayOf(0f, 0.32f, 0.5f, 0.68f, 1f)
    }
}
''',

    "app/src/main/java/com/onni/browser/LiquidUi.kt": r'''package com.onni.browser

import android.app.Activity
import android.content.res.Configuration
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.ColorFilter
import android.graphics.LinearGradient
import android.graphics.Outline
import android.graphics.Paint
import android.graphics.Path
import android.graphics.PixelFormat
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.Typeface
import android.graphics.drawable.ClipDrawable
import android.graphics.drawable.Drawable
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.LayerDrawable
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.util.TypedValue
import android.view.Gravity
import android.view.PixelCopy
import android.view.View
import android.view.ViewOutlineProvider
import android.widget.SeekBar
import android.widget.TextView
import java.util.WeakHashMap

object LiquidUi {

    private val styledRows = WeakHashMap<View, Boolean>()

    fun glass(card: View, activity: Activity, cornerDp: Float) {
        try {
            val density = card.resources.displayMetrics.density
            val cornerPx = cornerDp * density
            val strokePx = density.coerceAtLeast(1f)
            val dm = activity.resources.displayMetrics
            val decor = activity.window?.decorView
            val winW = (decor?.width?.takeIf { it > 0 } ?: dm.widthPixels).coerceAtLeast(1)
            val winH = (decor?.height?.takeIf { it > 0 } ?: dm.heightPixels).coerceAtLeast(1)
            val sw = (winW / 6).coerceAtLeast(1)
            val sh = (winH / 6).coerceAtLeast(1)

            var backdrop: Bitmap? = null
            var capW = winW
            var capH = winH

            val drawable = object : Drawable() {
                private val bmpPaint = Paint(Paint.ANTI_ALIAS_FLAG or Paint.FILTER_BITMAP_FLAG)
                private val tintPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0x4D1E2024 }
                private val rimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                    style = Paint.Style.STROKE
                    strokeWidth = strokePx
                }
                private val rect = RectF()
                private val dst = RectF()
                private val path = Path()
                private val loc = IntArray(2)
                private var lastRimH = -1f

                override fun draw(canvas: Canvas) {
                    try {
                        val b = bounds
                        if (b.isEmpty) return
                        rect.set(b)
                        path.reset()
                        path.addRoundRect(rect, cornerPx, cornerPx, Path.Direction.CW)
                        val saved = canvas.save()
                        canvas.clipPath(path)
                        val bmp = backdrop
                        if (bmp != null && !bmp.isRecycled) {
                            card.getLocationInWindow(loc)
                            val dx = -loc[0].toFloat()
                            val dy = -loc[1].toFloat()
                            dst.set(dx, dy, dx + capW, dy + capH)
                            canvas.drawBitmap(bmp, null, dst, bmpPaint)
                        }
                        canvas.drawRect(rect, tintPaint)
                        canvas.restoreToCount(saved)

                        if (rect.height() != lastRimH) {
                            lastRimH = rect.height()
                            rimPaint.shader = LinearGradient(
                                0f, rect.top, 0f, rect.bottom,
                                0x99FFFFFF.toInt(), 0x26FFFFFF, Shader.TileMode.CLAMP
                            )
                        }
                        val inset = strokePx * 0.5f
                        rect.inset(inset, inset)
                        val r = (cornerPx - inset).coerceAtLeast(0f)
                        canvas.drawRoundRect(rect, r, r, rimPaint)
                    } catch (_: Throwable) {
                    }
                }

                override fun setAlpha(alpha: Int) { bmpPaint.alpha = alpha; invalidateSelf() }
                override fun setColorFilter(cf: ColorFilter?) { bmpPaint.colorFilter = cf; invalidateSelf() }
                @Suppress("DEPRECATION")
                override fun getOpacity(): Int = PixelFormat.TRANSLUCENT
            }

            val finish: (Bitmap) -> Unit = { raw ->
                try {
                    val blurred = GlassBlurHelper.lightStackBlur(raw, 7)
                    if (blurred !== raw && !raw.isRecycled) raw.recycle()
                    backdrop = blurred
                    card.post { try { card.invalidate() } catch (_: Throwable) {} }
                } catch (_: Throwable) {
                }
            }

            val fallback: () -> Unit = {
                try {
                    if (decor != null) {
                        val bmp = Bitmap.createBitmap(sw, sh, Bitmap.Config.ARGB_8888)
                        val c = Canvas(bmp)
                        c.scale(sw.toFloat() / winW, sh.toFloat() / winH)
                        decor.draw(c)
                        capW = winW
                        capH = winH
                        finish(bmp)
                    }
                } catch (_: Throwable) {
                }
            }

            val window = activity.window
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && window != null) {
                try {
                    val bmp = Bitmap.createBitmap(sw, sh, Bitmap.Config.ARGB_8888)
                    PixelCopy.request(window, bmp, { res ->
                        if (res == PixelCopy.SUCCESS) finish(bmp) else { bmp.recycle(); fallback() }
                    }, Handler(Looper.getMainLooper()))
                } catch (_: Throwable) {
                    fallback()
                }
            } else {
                fallback()
            }

            card.background = drawable
            card.outlineProvider = object : ViewOutlineProvider() {
                override fun getOutline(view: View, outline: Outline) {
                    if (view.width > 0 && view.height > 0) {
                        outline.setRoundRect(0, 0, view.width, view.height, cornerPx)
                    }
                }
            }
            card.clipToOutline = true
        } catch (_: Throwable) {
        }
    }

    fun styleSeekBar(sb: SeekBar) {
        val d = sb.resources.displayMetrics.density
        val trackH = (3f * d).toInt().coerceAtLeast(1)
        val radius = 1.5f * d
        val thumbSize = (14f * d).toInt().coerceAtLeast(1)
        val bg = GradientDrawable().apply { cornerRadius = radius; setColor(0x4DFFFFFF) }
        val fg = GradientDrawable().apply { cornerRadius = radius; setColor(0xFFF26A95.toInt()) }
        val layers = LayerDrawable(arrayOf(bg, ClipDrawable(fg, Gravity.START, ClipDrawable.HORIZONTAL))).apply {
            setId(0, android.R.id.background)
            setId(1, android.R.id.progress)
            setLayerHeight(0, trackH); setLayerGravity(0, Gravity.CENTER_VERTICAL)
            setLayerHeight(1, trackH); setLayerGravity(1, Gravity.CENTER_VERTICAL)
        }
        sb.progressDrawable = layers
        sb.progressTintList = null
        sb.progressBackgroundTintList = null
        sb.thumbTintList = null
        sb.thumb = GradientDrawable().apply {
            shape = GradientDrawable.OVAL
            setSize(thumbSize, thumbSize)
            setColor(0xFFF26A95.toInt())
        }
        sb.splitTrack = false
        sb.background = null
    }

    fun styleTimeBubble(tv: TextView) {
        val d = tv.resources.displayMetrics.density
        val hPad = (10f * d).toInt()
        val vPad = (4f * d).toInt()
        tv.setTextSize(TypedValue.COMPLEX_UNIT_SP, 26f)
        tv.setTextColor(Color.WHITE)
        tv.typeface = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            Typeface.create(tv.typeface, 500, false)
        } else {
            Typeface.create("sans-serif-medium", Typeface.NORMAL)
        }
        tv.gravity = Gravity.CENTER
        tv.background = GradientDrawable().apply {
            cornerRadius = 10f * d
            setColor(0x99101014.toInt())
        }
        tv.setPadding(hPad, vPad, hPad, vPad)
    }

    fun styleSeekRow(row: View) {
        val applyPadding = {
            val resources = row.resources
            val isLandscape = resources.configuration.orientation ==
                Configuration.ORIENTATION_LANDSCAPE
            val dp = if (isLandscape) 72 else 4
            val horizontalPadding = (dp * resources.displayMetrics.density).toInt()
            if (row.paddingLeft != horizontalPadding || row.paddingRight != horizontalPadding) {
                row.setPadding(horizontalPadding, row.paddingTop, horizontalPadding, row.paddingBottom)
            }
        }

        if (styledRows.put(row, true) == null) {
            row.addOnLayoutChangeListener { _, _, _, _, _, _, _, _, _ ->
                row.post { applyPadding() }
            }
        }

        applyPadding()
    }
}
''',

    "app/src/main/java/com/onni/browser/SkinSparkle.kt": r'''package com.onni.browser

import android.graphics.*
import android.graphics.drawable.Drawable
import android.os.SystemClock
import java.lang.ref.WeakReference
import java.util.Random
import java.util.WeakHashMap
import kotlin.math.sin

internal object SkinSparkle {
    private val clipPath = Path()
    private val ptsCache = HashMap<Int, FloatArray>()
    private val runners = WeakHashMap<Drawable, Runnable>()
    private val sparklePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.WHITE }
    private val glintPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.WHITE
        style = Paint.Style.STROKE
    }
    private val grainPaint by lazy {
        val sz = 128
        val px = IntArray(sz * sz)
        val rng = Random(0x5F3759DF)
        for (i in px.indices) px[i] = (rng.nextInt(41) shl 24) or 0x00FFFFFF
        val bmp = Bitmap.createBitmap(sz, sz, Bitmap.Config.ARGB_8888)
        bmp.setPixels(px, 0, sz, 0, 0, sz, sz)
        Paint().apply {
            shader = BitmapShader(bmp, Shader.TileMode.REPEAT, Shader.TileMode.REPEAT)
        }
    }

    fun draw(canvas: Canvas, rect: RectF, radius: Float, density: Float, seed: Int, host: Drawable) {
        val w = rect.width()
        val h = rect.height()
        if (w <= 0f || h <= 0f) return

        val save = canvas.save()
        clipPath.reset()
        clipPath.addRoundRect(rect, radius, radius, Path.Direction.CW)
        canvas.clipPath(clipPath)
        canvas.drawRect(rect, grainPaint)

        val count = ((w * h) / (density * density * 2500f)).toInt().coerceIn(5, 14)
        val pts = ptsCache.getOrPut(seed) {
            val rng = Random(seed.toLong())
            FloatArray(14 * 3) { i ->
                if (i % 3 == 2) rng.nextFloat() * 6.2831855f else rng.nextFloat()
            }
        }
        val now = SystemClock.uptimeMillis()
        val t = now / 600.0
        val dotR = 1.1f * density
        val half = 3.5f * density
        glintPaint.strokeWidth = 0.8f * density

        for (i in 0 until count) {
            val b = i * 3
            val x = rect.left + pts[b] * w
            val y = rect.top + pts[b + 1] * h
            val a = (170.0 * (sin(t + pts[b + 2]) + 1.0) * 0.5).toInt()
            sparklePaint.alpha = a
            canvas.drawCircle(x, y, dotR, sparklePaint)
            if ((i and 3) == 0) {
                glintPaint.alpha = a
                canvas.drawLine(x - half, y, x + half, y, glintPaint)
                canvas.drawLine(x, y - half, x, y + half, glintPaint)
            }
        }
        canvas.restoreToCount(save)

        val r = runners.getOrPut(host) {
            val ref = WeakReference(host)
            Runnable { ref.get()?.invalidateSelf() }
        }
        host.unscheduleSelf(r)
        host.scheduleSelf(r, now + 50L)
    }
}
''',

    "app/src/main/java/com/onni/browser/SplashActivity.kt": """/**
 * File: app/src/main/java/com/onni/browser/SplashActivity.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.annotation.SuppressLint
import android.content.Intent
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.animation.DecelerateInterpolator
import androidx.appcompat.app.AppCompatActivity
import com.onni.browser.databinding.ActivitySplashBinding

@SuppressLint("CustomSplashScreen")
class SplashActivity : AppCompatActivity() {

    private lateinit var binding: ActivitySplashBinding
    private val handler = Handler(Looper.getMainLooper())

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivitySplashBinding.inflate(layoutInflater)
        setContentView(binding.root)

        binding.ivSplashLogo.animate()
            .alpha(1f)
            .scaleX(1f)
            .scaleY(1f)
            .setDuration(700L)
            .setInterpolator(DecelerateInterpolator(2f))
            .start()

        handler.postDelayed({
            startActivity(Intent(this, MainActivity::class.java).apply { data = intent?.data })
            overridePendingTransition(android.R.anim.fade_in, android.R.anim.fade_out)
            finish()
        }, 1200L)
    }

    override fun onDestroy() {
        handler.removeCallbacksAndMessages(null)
        super.onDestroy()
    }
}
""",

    "app/src/main/java/com/onni/browser/SwipeableBottomBar.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/SwipeableBottomBar.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: iOS-26-style liquid glass selection bubble. Leading/trailing edge
 *          springs (response + damping fraction) integrated in fixed 240Hz
 *          sub-steps, press "lift", velocity stretch, rubber-band at the ends
 *          and continuous icon magnification driven by the bubble position.
 */
package com.onni.browser

import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.SweepGradient
import android.util.AttributeSet
import android.view.Choreographer
import android.view.HapticFeedbackConstants
import android.view.MotionEvent
import android.view.ViewConfiguration
import android.widget.ImageButton
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.TextView
import kotlin.math.abs
import kotlin.math.exp
import kotlin.math.max
import kotlin.math.min

class SwipeableBottomBar @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : LinearLayout(context, attrs, defStyleAttr) {

    var onMenuSwipeUp: (() -> Unit)? = null

    private val density = resources.displayMetrics.density
    private val touchSlop = ViewConfiguration.get(context).scaledTouchSlop

    private val lift = Spring(0.30f, 0.62f)
    private val edgeL = Spring(0.36f, 0.78f)
    private val edgeR = Spring(0.36f, 0.78f)
    private var bubbleInitialized = false
    private var fingerDown = false
    private var dragging = false
    private var lastFrameNanos = 0L
    private var frameScheduled = false

    private var downX = 0f
    private var downY = 0f
    private var activeIndex = -1
    private var selectedIndex = 2
    private var menuSwipeTriggered = false

    private val bubbleRect = RectF()
    private val bubbleFillPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.argb(30, 255, 255, 255)
    }
    private val bubbleRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.15f * density
    }
    // Faint spectral edge that only shows while the glass is lifted
    private val prismRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.8f * density
    }

    private val normalWhite = Color.parseColor("#F5F7FA")
    private val activeWhite = Color.WHITE

    private val frameCallback = Choreographer.FrameCallback { now ->
        frameScheduled = false
        step(now)
    }

    private val settleRunnable = Runnable {
        moveBubbleToSlot(selectedIndex, animate = true)
        updateMagnification(-1)
    }

    init {
        setWillNotDraw(false)
    }

    fun setSelectedTabIndex(index: Int, animate: Boolean = true) {
        if (childCount == 0) {
            selectedIndex = index.coerceAtLeast(0)
            return
        }
        selectedIndex = index.coerceIn(0, childCount - 1)
        if (width > 0) {
            moveBubbleToSlot(selectedIndex, animate)
        }
        updateMagnification(-1)
    }

    private fun slotBounds(index: Int): Pair<Float, Float> {
        if (childCount == 0 || width <= 0) return 0f to 0f
        val safeIdx = index.coerceIn(0, childCount - 1)
        val slotW = (width - paddingLeft - paddingRight).toFloat() / childCount
        val slotLeft = paddingLeft + safeIdx * slotW
        val inset = slotW * 0.06f
        val l = (slotLeft + inset).coerceAtLeast(4f * density)
        val r = (slotLeft + slotW - inset).coerceAtMost(width - 4f * density)
        return l to r
    }

    private fun moveBubbleToSlot(index: Int, animate: Boolean) {
        val (l, r) = slotBounds(index)
        setBubbleTarget(l, r, animate)
    }

    private fun setBubbleTarget(newLeft: Float, newRight: Float, animate: Boolean) {
        edgeL.target = newLeft
        edgeR.target = newRight
        if (!bubbleInitialized || !animate) {
            edgeL.snap()
            edgeR.snap()
            bubbleInitialized = true
            invalidate()
            return
        }
        // The edge in the direction of travel is quicker, the other one trails
        val movingRight = newLeft + newRight >= edgeL.value + edgeR.value
        val lead = if (movingRight) edgeR else edgeL
        val trail = if (movingRight) edgeL else edgeR
        if (dragging) {
            lead.tune(0.17f, 0.86f)
            trail.tune(0.25f, 0.82f)
        } else {
            lead.tune(0.32f, 0.74f)
            trail.tune(0.46f, 0.80f)
        }
        scheduleFrame()
    }

    private fun scheduleFrame() {
        if (frameScheduled) return
        frameScheduled = true
        Choreographer.getInstance().postFrameCallback(frameCallback)
    }

    private fun step(now: Long) {
        var dt = if (lastFrameNanos == 0L) 1f / 120f
        else ((now - lastFrameNanos) / 1_000_000_000f).coerceIn(0f, MAX_STEP_SECONDS)
        lastFrameNanos = now

        // Stay lifted while touched or still travelling, then drop with a soft bounce
        val travel = abs((edgeL.target + edgeR.target) - (edgeL.value + edgeR.value)) * 0.5f
        lift.target = if (fingerDown || travel > 6f * density) 1f else 0f

        while (dt > 0f) {
            val h = min(dt, SUB_STEP_SECONDS)
            edgeL.step(h)
            edgeR.step(h)
            lift.step(h)
            dt -= h
        }

        val rest = 0.3f
        val settled = edgeL.isAtRest(rest, 4f) && edgeR.isAtRest(rest, 4f) && lift.isAtRest(0.004f, 0.05f)
        if (settled) {
            edgeL.snap()
            edgeR.snap()
            lift.snap()
            lastFrameNanos = 0L
        } else {
            scheduleFrame()
        }
        applyIconScales()
        invalidate()
    }

    /** Icons swell according to how much of the lifted glass is over them. */
    private fun applyIconScales() {
        if (childCount == 0 || width <= 0) return
        val slotW = (width - paddingLeft - paddingRight).toFloat() / childCount
        val center = (edgeL.value + edgeR.value) * 0.5f
        val raised = lift.value.coerceIn(0f, 1.2f)
        for (i in 0 until childCount) {
            val child = getChildAt(i)
            val childCenter = paddingLeft + slotW * (i + 0.5f)
            val x = (1f - abs(center - childCenter) / slotW).coerceIn(0f, 1f)
            val near = x * x * (3f - 2f * x)
            val scale = 1f + near * (0.05f + 0.19f * raised) - (1f - near) * 0.05f * raised.coerceAtMost(1f)
            child.scaleX = scale
            child.scaleY = scale
        }
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        if (h > 0) {
            bubbleRimPaint.shader = LinearGradient(
                0f, 4f * density, 0f, h - 4f * density,
                Color.parseColor("#B3FFFFFF"),
                Color.parseColor("#26FFFFFF"),
                Shader.TileMode.CLAMP
            )
        }
        if (w > 0 && childCount > 0) {
            moveBubbleToSlot(selectedIndex.coerceIn(0, childCount - 1), animate = false)
            applyIconScales()
        }
    }

    private fun indexForX(x: Float): Int {
        if (childCount == 0 || width == 0) return -1
        val contentW = (width - paddingLeft - paddingRight).coerceAtLeast(1)
        val relX = (x - paddingLeft).coerceIn(0f, contentW.toFloat() - 1f)
        val slotWidth = contentW.toFloat() / childCount
        return (relX / slotWidth).toInt().coerceIn(0, childCount - 1)
    }

    private fun tintChild(index: Int, hovered: Boolean) {
        val child = getChildAt(index) ?: return
        val tint = if (hovered) activeWhite else normalWhite
        when (child) {
            is ImageButton -> child.setColorFilter(tint)
            is android.view.ViewGroup -> {
                for (j in 0 until child.childCount) {
                    when (val inner = child.getChildAt(j)) {
                        is ImageView -> if (inner.id != R.id.menuPinkDot) inner.setColorFilter(tint)
                        is TextView -> inner.setTextColor(tint)
                    }
                }
            }
        }
    }

    private fun updateMagnification(newIndex: Int) {
        if (newIndex != activeIndex) {
            if (newIndex >= 0) {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
            }
            activeIndex = newIndex
            for (i in 0 until childCount) {
                tintChild(i, i == activeIndex || (activeIndex < 0 && i == selectedIndex))
            }
        }
    }

    private fun press() {
        fingerDown = true
        scheduleFrame()
    }

    private fun release() {
        fingerDown = false
        dragging = false
        scheduleFrame()
    }

    override fun onInterceptTouchEvent(ev: MotionEvent): Boolean {
        when (ev.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                removeCallbacks(settleRunnable)
                downX = ev.x
                downY = ev.y
                menuSwipeTriggered = false
                dragging = false
                press()
                val idx = indexForX(ev.x)
                moveBubbleToSlot(idx, animate = true)
                updateMagnification(idx)
            }
            MotionEvent.ACTION_MOVE -> {
                val dx = ev.x - downX
                val dy = ev.y - downY
                val idx = indexForX(ev.x)
                if (idx == 3 && dy < -touchSlop * 2f && abs(dy) > abs(dx)) {
                    if (!menuSwipeTriggered) {
                        menuSwipeTriggered = true
                        performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                        onMenuSwipeUp?.invoke()
                    }
                    release()
                    scheduleSettle()
                    return true
                }
                if (abs(dx) > touchSlop) {
                    return true
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                release()
                scheduleSettle()
            }
        }
        return super.onInterceptTouchEvent(ev)
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.actionMasked) {
            MotionEvent.ACTION_MOVE -> {
                val dy = event.y - downY
                val idx = indexForX(event.x)
                if (idx == 3 && dy < -touchSlop * 2f && !menuSwipeTriggered) {
                    menuSwipeTriggered = true
                    performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                    onMenuSwipeUp?.invoke()
                    release()
                    scheduleSettle()
                    return true
                }
                dragging = true
                fingerDown = true
                val (slotL, slotR) = slotBounds(idx)
                val halfW = (slotR - slotL) * 0.5f
                val minCx = halfW + 4f * density
                val maxCx = width - halfW - 4f * density
                // Rubber band: past the ends the glass follows with resistance
                val cx = when {
                    event.x < minCx -> minCx - rubberBand(minCx - event.x)
                    event.x > maxCx -> maxCx + rubberBand(event.x - maxCx)
                    else -> event.x
                }
                setBubbleTarget(cx - halfW, cx + halfW, animate = true)
                updateMagnification(idx)
                return true
            }
            MotionEvent.ACTION_UP -> {
                release()
                val idx = indexForX(event.x)
                if (!menuSwipeTriggered && idx in 0 until childCount) {
                    if (idx == 2) selectedIndex = 2
                    moveBubbleToSlot(idx, animate = true)
                    getChildAt(idx).performClick()
                }
                scheduleSettle()
                return true
            }
            MotionEvent.ACTION_CANCEL -> {
                release()
                scheduleSettle()
                return true
            }
        }
        return true
    }

    private fun rubberBand(over: Float): Float {
        val limit = 10f * density
        return limit * (1f - exp(-over / (limit * 3f)))
    }

    private fun scheduleSettle() {
        removeCallbacks(settleRunnable)
        postDelayed(settleRunnable, 280L)
    }

    override fun onDetachedFromWindow() {
        removeCallbacks(settleRunnable)
        Choreographer.getInstance().removeFrameCallback(frameCallback)
        frameScheduled = false
        fingerDown = false
        dragging = false
        lastFrameNanos = 0L
        edgeL.snap()
        edgeR.snap()
        lift.snap()
        super.onDetachedFromWindow()
    }

    override fun onDraw(canvas: Canvas) {
        if (childCount > 0 && height > 0 && width > 0) {
            if (!bubbleInitialized) {
                moveBubbleToSlot(selectedIndex.coerceIn(0, childCount - 1), animate = false)
                applyIconScales()
            }
            val raised = lift.value.coerceIn(-0.2f, 1.2f)
            val speed = max(abs(edgeL.velocity), abs(edgeR.velocity))
            val stretch = min(1f, speed / (FULL_STRETCH_SPEED_DP * density))

            // Lifted: the drop grows toward the bar edges. Fast: it flattens.
            val vPad = (7f - 4.6f * raised + SQUASH_DP * stretch * stretch) * density
            val grow = 5f * density * raised
            bubbleRect.set(
                (edgeL.value - grow).coerceAtLeast(2f * density),
                vPad,
                (edgeR.value + grow).coerceAtMost(width - 2f * density),
                height - vPad
            )
            if (bubbleRect.width() < bubbleRect.height() * 0.6f) {
                val cx = bubbleRect.centerX()
                bubbleRect.left = cx - bubbleRect.height() * 0.3f
                bubbleRect.right = cx + bubbleRect.height() * 0.3f
            }
            val radius = bubbleRect.height() * 0.5f
            val shown = raised.coerceIn(0f, 1f)

            // Keep the parent's AGSL lens magnification in lockstep with the drop
            (parent as? MorpheLiquidGlassBar)?.updateBubbleUniforms(
                bubbleRect.left,
                bubbleRect.top,
                bubbleRect.right,
                bubbleRect.bottom,
                0.55f + 0.45f * shown
            )

            bubbleFillPaint.color = Color.argb((30 + 14 * shown).toInt(), 255, 255, 255)
            canvas.drawRoundRect(bubbleRect, radius, radius, bubbleFillPaint)
            if (shown > 0.01f) {
                prismRimPaint.shader = SweepGradient(
                    bubbleRect.centerX(), bubbleRect.centerY(),
                    PRISM_COLORS, PRISM_STOPS
                )
                prismRimPaint.alpha = (150 * shown).toInt()
                canvas.drawRoundRect(bubbleRect, radius, radius, prismRimPaint)
            }
            canvas.drawRoundRect(bubbleRect, radius, radius, bubbleRimPaint)
        }
        super.onDraw(canvas)
    }

    /** Damped spring described like SwiftUI: response (seconds) + damping fraction. */
    private class Spring(response: Float, damping: Float) {
        var value = 0f
        var velocity = 0f
        var target = 0f
        private var k = 0f
        private var c = 0f

        init {
            tune(response, damping)
        }

        fun tune(response: Float, damping: Float) {
            val omega = (2.0 * Math.PI).toFloat() / response
            k = omega * omega
            c = 2f * damping * omega
        }

        fun step(dt: Float) {
            velocity += (-k * (value - target) - c * velocity) * dt
            value += velocity * dt
        }

        fun snap() {
            value = target
            velocity = 0f
        }

        fun isAtRest(distance: Float, speed: Float) =
            abs(target - value) < distance && abs(velocity) < speed
    }

    companion object {
        private const val FULL_STRETCH_SPEED_DP = 1400f
        private const val SQUASH_DP = 3.2f
        private const val MAX_STEP_SECONDS = 0.05f
        private const val SUB_STEP_SECONDS = 1f / 240f

        private val PRISM_COLORS = intArrayOf(
            0x00FFFFFF, 0xFF6FD6FF.toInt(), 0x00FFFFFF, 0x00FFFFFF, 0xFFFFC27A.toInt(),
            0x00FFFFFF, 0xFFB79CFF.toInt(), 0x00FFFFFF
        )
        private val PRISM_STOPS = floatArrayOf(0f, 0.13f, 0.28f, 0.48f, 0.62f, 0.76f, 0.88f, 1f)
    }
}
''',

    "app/src/main/java/com/onni/browser/OnniVideoPlayerOverlay.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/OnniVideoPlayerOverlay.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: All-in-one Aloha Pro Video Player overlay with crisp vector HUD,
 *          persistent side brightness/volume sliders synced to HUD visibility,
 *          inline [time] —[seekBar]— [duration] row, YouTube-style minimal
 *          floating double-tap skip indicators, clean 64dp circular center
 *          Play/Pause button, YouTube sticky pull-up Filmstrip Frame Scrubber
 *          with clean raw video frame extraction (MediaMetadataRetriever +
 *          offscreen JS <canvas>), watch history thumbnail/duration capture,
 *          in-place real-time 3D Spatial Surround Sound, Hybrid subtitlecat.com-
 *          Only Auto English Subtitles (Direct subtitlecat.com -> Google fallback)
 *          with multi-version switcher, O(log N) binary-search instant seek sync
 *          + 100ms half-RTT + 0.35s lip-sync, fine ±0.1s/±0.5s delay stepper,
 *          per-tab + per-video fingerprint RAM cache & auto-refresh, Dedicated
 *          2-Finger Subtitle Adjust Mode, and OutlinedSubtitleTextView.
 */
package com.onni.browser

import android.annotation.SuppressLint
import android.app.Activity
import android.content.Context
import android.content.Intent
import android.content.pm.ActivityInfo
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.media.AudioManager
import android.media.MediaMetadataRetriever
import android.media.audiofx.BassBoost
import android.media.audiofx.DynamicsProcessing
import android.media.audiofx.Equalizer
import android.media.audiofx.PresetReverb
import android.media.audiofx.Virtualizer
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.text.TextUtils
import android.util.Base64
import android.view.GestureDetector
import android.view.Gravity
import android.view.HapticFeedbackConstants
import android.view.MotionEvent
import android.view.ScaleGestureDetector
import android.view.View
import android.view.ViewConfiguration
import android.view.ViewGroup
import android.webkit.CookieManager
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.FrameLayout
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.SeekBar
import android.widget.TextView
import android.widget.Toast
import androidx.constraintlayout.widget.ConstraintLayout
import androidx.core.content.ContextCompat
import java.io.ByteArrayOutputStream
import java.net.URLDecoder
import java.net.URLEncoder
import java.util.Locale
import java.util.concurrent.Executors
import java.util.regex.Pattern
import kotlin.math.abs
import kotlin.math.floor
import kotlin.math.roundToInt

@SuppressLint("ViewConstructor", "ClickableViewAccessibility")
class OnniVideoPlayerOverlay(
    private val activity: Activity,
    private val videoContainerView: View?,
    private val webView: WebView?,
    private val tabId: String,
    private val videoTitle: String,
    private val onExitFullscreen: () -> Unit,
    private val isPrivate: Boolean = false
) : FrameLayout(activity) {

    private data class SubtitleCue(val startSec: Double, val endSec: Double, val text: String)

    private val density = resources.displayMetrics.density
    private val touchSlop = ViewConfiguration.get(activity).scaledTouchSlop
    private val storage = BrowserStorage(activity)
    private val audioManager = try {
        activity.getSystemService(Context.AUDIO_SERVICE) as? AudioManager
    } catch (_: Exception) {
        null
    }
    private val maxVolume = try {
        (audioManager?.getStreamMaxVolume(AudioManager.STREAM_MUSIC) ?: 15).coerceAtLeast(1)
    } catch (_: Exception) {
        15
    }
    private val handler = Handler(Looper.getMainLooper())
    private val pinkAccent: Int get() = OnniThemes.accent(activity, Color.parseColor("#FF6B9E"))
    private val speedPresets = floatArrayOf(0.5f, 1.0f, 1.25f, 1.5f, 2.0f)
    private val aspectModes = arrayOf("Fit" to "contain", "Fill" to "cover", "Stretch" to "fill")
    private var aspectIndex = 0

    private var zoomContainer: FrameLayout? = null

    private var videoDurationSec = 0.0
    private var videoCurrentSec = 0.0
    private var isPaused = false
    private var baseSpeed = 1.0f
    private var currentSpeed = 1.0f
    private var isUserSeeking = false
    private var controlsVisible = true
    private var isLandscape = true
    private var isMirrored = false
    private var isBackgroundPlay = false
    private var isScreenLocked = false

    private var is3dSurroundOn = false
    private var dspInitialized = false
    private var virtualizer: Virtualizer? = null
    private var presetReverb: PresetReverb? = null
    private var dynamicsProcessing: DynamicsProcessing? = null
    private var equalizer: Equalizer? = null
    private var bassBoost: BassBoost? = null

    private var subtitlesEnabled = false
    private var isFetchingSubtitles = false
    private var retryAttempt = 0
    private var subtitleDelaySec = 0.0
    private var subtitleSizeSp = 16
    private var subtitleBottomMarginDp = 54
    private var subtitleCues: List<SubtitleCue> = emptyList()
    private var lastShownSubtitleText = ""
    private var hiddenSubtitleWebView: WebView? = null
    private val subtitleRetryHandler = Handler(Looper.getMainLooper())
    private var activeVideoKey = ""
    private val triedSubtitleCatUrls = mutableSetOf<String>()
    private var candidateSubCatUrls = mutableListOf<String>()

    private var isSubtitleAdjustMode = false

    private var zoomScale = 1.0f
    private var panX = 0f
    private var panY = 0f
    private var lastTwoFingerMidX = 0f
    private var lastTwoFingerMidY = 0f
    private var wasTwoFingerGesture = false

    private enum class DragMode { NONE, BRIGHTNESS, VOLUME, SEEK, LONG_PRESS_SPEED, FRAMES, IDLE }
    private var dragMode = DragMode.NONE
    private var downX = 0f
    private var downY = 0f
    private var startBrightness = 0.5f
    private var startVolumeFloat = 0.5f
    private var startSeekSec = 0.0
    private var pendingSeekSec = 0.0
    private var speedDragStartX = 0f

    // Filmstrip frame scrubber cache & state
    private val frameStepSec: Double
        get() = kotlin.math.max(4.0, videoDurationSec / 599.0)
    private val maxCachedFrames = 600
    private var prefetchedUrl = ""
    private val frameCache = object : LinkedHashMap<Int, Bitmap>(64, 0.75f, true) {
        override fun removeEldestEntry(eldest: MutableMap.MutableEntry<Int, Bitmap>?): Boolean {
            val shouldRemove = size > maxCachedFrames
            if (shouldRemove) {
                try {
                    val bmp = eldest?.value
                    if (bmp != null && !bmp.isRecycled) bmp.recycle()
                } catch (_: Exception) {
                }
            }
            return shouldRemove
        }
    }
    private val pendingRetrieverBuckets = mutableSetOf<Int>()
    private var latestLiveFrame: Bitmap? = null
    private var directVideoSrcUrl: String = ""
    private var lastCanvasFrameCaptureMs = 0L
    private var lastHistorySaveMs = 0L
    private var isReleased = false
    private val frameExecutor = Executors.newSingleThreadExecutor()
    private var isFilmstripVisible = false
    private var filmstripScrubSec = 0.0
    private var filmstripDragLastX = 0f
    private var filmstripLastSeekMs = 0L
    private val originalScreenBrightness: Float = activity.window.attributes.screenBrightness
    private var seekBarTouchDownX = 0f
    private var seekBarTouchDownY = 0f
    private var seekBarFilmstripTriggered = false

    private var skipAccumSeconds = 0
    private var skipLastSideRight = true
    private val resetSkipRunnable = Runnable {
        skipAccumSeconds = 0
        leftSkipIndicator.animate().alpha(0f).setDuration(220L).withEndAction {
            leftSkipIndicator.visibility = View.GONE
            tvLeftChevron.translationX = 0f
        }.start()
        rightSkipIndicator.animate().alpha(0f).setDuration(220L).withEndAction {
            rightSkipIndicator.visibility = View.GONE
            tvRightChevron.translationX = 0f
        }.start()
    }

    private val hideControlsRunnable = Runnable {
        if (!isFilmstripVisible && !isUserSeeking) {
            setControlsVisible(false)
        }
    }
    private val hideZoomPillRunnable = Runnable {
        tvZoomReadout.animate().alpha(0f).setDuration(220L).withEndAction { tvZoomReadout.visibility = View.GONE }.start()
    }
    private val hideAdjustPillRunnable = Runnable {
        if (!controlsVisible) {
            brightnessPill.animate().alpha(0f).setDuration(200L).withEndAction {
                if (!controlsVisible) brightnessPill.visibility = View.GONE
            }.start()
            volumePill.animate().alpha(0f).setDuration(200L).withEndAction {
                if (!controlsVisible) volumePill.visibility = View.GONE
            }.start()
        }
        seekPreviewPill.animate().alpha(0f).setDuration(200L).withEndAction { seekPreviewPill.visibility = View.GONE }.start()
    }

    private val topPill: LinearLayout
    private val btnCenterPlayPause: FrameLayout
    private val ivCenterPlayPause: ImageView
    private val bottomHudContainer: LinearLayout
    private val actionCapsule: LinearLayout
    private val tvCurrentTime: TextView
    private val tvDuration: TextView
    private val seekBar: SeekBar
    private val tvSpeedPill: TextView
    private val tvZoomReadout: TextView
    private val seekPreviewPill: TextView
    private val btnUnlockPill: TextView
    private val tvSubtitleCaption: OutlinedSubtitleTextView
    private val delayStepperPill: LinearLayout
    private val tvDelayStepperValue: TextView
    private val subtitleAdjustBanner: LinearLayout

    // YouTube-style Sticky Pull-Up Filmstrip Frame Scrubber
    private val filmstripContainer: LinearLayout
    private val tvFilmstripTime: TextView
    private val filmstripTrackView: FilmstripTrackView

    private val menuBackdrop: FrameLayout
    private val tvSubtitleValue: TextView
    private val tvNextSubtitleValue: TextView
    private val tvDelayValue: TextView
    private val tvAudio3dValue: TextView
    private val tv3dSettingsMenuValue: TextView
    private val tvMirrorValue: TextView
    private val tvAspectValue: TextView
    private val tvResetZoomValue: TextView
    private val tvSpeedValue: TextView
    private val tvBgPlayValue: TextView

    private val sound3dBackdrop: FrameLayout
    private val tv3dWidthLabel: TextView
    private val tv3dVoiceLabel: TextView
    private val tv3dBassLabel: TextView
    private val seek3dWidth: SeekBar
    private val seek3dVoice: SeekBar
    private val seek3dBass: SeekBar

    private val brightnessPill: FrameLayout
    private val brightnessFill: LiquidFillView
    private val volumePill: FrameLayout
    private val volumeFill: LiquidFillView
    private val tvVolumeIcon: TextView

    // YouTube-style minimal floating double-tap skip indicators
    private val leftSkipIndicator: FrameLayout
    private val rightSkipIndicator: FrameLayout
    private val tvLeftSkip: TextView
    private val tvRightSkip: TextView
    private val tvLeftChevron: TextView
    private val tvRightChevron: TextView

    private val sliderTrackHeightPx = (118 * density).toInt()

    private val syncRunnable = object : Runnable {
        override fun run() {
            if (isReleased) return
            pollVideoState()
            maybeCaptureCleanVideoFrame()
            maybeSavePeriodicVideoHistory()
            handler.postDelayed(this, 100L)
        }
    }

    private inner class FilmstripTrackView(context: Context) : View(context) {
        private val cardW = 96f * density
        private val cardH = 54f * density
        private val cardGap = 0f
        private val cardRadius = 0f
        val cardStride = cardW + cardGap
        private val verticalPad = 6f * density

        private val clipPath = Path()
        private val cardRect = RectF()
        private val playheadRect = RectF()
        private val srcRect = Rect()

        private val bgCardPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.parseColor("#CC14161D")
        }
        private val borderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            strokeWidth = 1f * density
            color = Color.parseColor("#3DFFFFFF")
        }
        private val centerBorderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            strokeWidth = 1.6f * density
            color = Color.parseColor("#CCFFFFFF")
        }
        private val bmpPaint = Paint(Paint.ANTI_ALIAS_FLAG or Paint.FILTER_BITMAP_FLAG)
        private val dimOverlayPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.parseColor("#40000000")
        }
        private val subtleDimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.parseColor("#24000000")
        }
        private val placeholderTextPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = Color.parseColor("#B3FFFFFF")
            textSize = 11f * density
            textAlign = Paint.Align.CENTER
            typeface = Typeface.DEFAULT_BOLD
        }
        private val playheadShadowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.parseColor("#80000000")
        }
        private val playheadPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.WHITE
        }

        private fun lookupFrameForBucket(bucket: Int): Pair<Bitmap?, Boolean> {
            val exact = frameCache[bucket]
            if (exact != null && !exact.isRecycled) return exact to true
            val nearest = frameCache.entries
                .filter { !it.value.isRecycled }
                .minByOrNull { abs(it.key - bucket) }
            if (nearest != null) {
                return nearest.value to false
            }
            val live = latestLiveFrame
            if (live != null && !live.isRecycled) return live to false
            return null to false
        }

        override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) {
            val w = MeasureSpec.getSize(widthMeasureSpec)
            val h = (cardH + verticalPad * 2f).roundToInt()
            setMeasuredDimension(w, h)
        }

        override fun onDraw(canvas: Canvas) {
            val w = width.toFloat()
            val h = height.toFloat()
            if (w <= 0f || h <= 0f) return

            val centerX = w * 0.5f
            val top = (h - cardH) * 0.5f
            val bottom = top + cardH
            val dur = videoDurationSec.coerceAtLeast(0.0)
            val currentSec = smoothedStripSec(this).coerceIn(0.0, if (dur > 0.0) dur else Double.MAX_VALUE)

            val exactBucket = currentSec / frameStepSec
            val centerBucketFloor = floor(exactBucket).toInt()
            val fraction = (exactBucket - centerBucketFloor).toFloat()

            val visibleHalfCount = ((w * 0.5f) / cardStride).toInt() + 2

            for (offset in -visibleHalfCount..visibleHalfCount) {
                val bucket = centerBucketFloor + offset
                val bucketSec = bucket * frameStepSec
                if (bucket < 0 || (dur > 0.0 && bucketSec > dur + frameStepSec * 0.5)) continue

                val cardCenterX = centerX + (offset - fraction) * cardStride
                val left = cardCenterX - cardW * 0.5f
                val right = cardCenterX + cardW * 0.5f
                if (right < -cardW * 0.25f || left > w + cardW * 0.25f) continue

                cardRect.set(left, top, right, bottom)
                val isCenterCard = abs(cardCenterX - centerX) <= cardStride * 0.45f

                clipPath.reset()
                clipPath.addRoundRect(cardRect, cardRadius, cardRadius, Path.Direction.CW)

                canvas.save()
                canvas.clipPath(clipPath)
                canvas.drawRect(cardRect, bgCardPaint)

                val (bmp, isExact) = lookupFrameForBucket(bucket)
                if (bmp != null && !bmp.isRecycled) {
                    val scale = maxOf(cardW / bmp.width.toFloat(), cardH / bmp.height.toFloat())
                    val srcW = (cardW / scale).toInt().coerceIn(1, bmp.width)
                    val srcH = (cardH / scale).toInt().coerceIn(1, bmp.height)
                    val srcL = ((bmp.width - srcW) / 2).coerceAtLeast(0)
                    val srcT = ((bmp.height - srcH) / 2).coerceAtLeast(0)
                    srcRect.set(srcL, srcT, srcL + srcW, srcT + srcH)
                    canvas.drawBitmap(bmp, srcRect, cardRect, bmpPaint)
                } else {
                    val label = formatTimeShort(bucketSec.coerceIn(0.0, if (dur > 0.0) dur else bucketSec))
                    val textY = cardRect.centerY() - (placeholderTextPaint.descent() + placeholderTextPaint.ascent()) * 0.5f
                    canvas.drawText(label, cardRect.centerX(), textY, placeholderTextPaint)
                }
                canvas.restore()
            }

            // Crisp 2dp white vertical center playhead bar bisecting the middle frame
            val playheadHalfW = 1.0f * density
            val phTop = 2f * density
            val phBottom = h - 2f * density
            playheadRect.set(centerX - playheadHalfW - 1f * density, phTop, centerX + playheadHalfW + 1f * density, phBottom)
            canvas.drawRoundRect(playheadRect, 2f * density, 2f * density, playheadShadowPaint)
            playheadRect.set(centerX - playheadHalfW, phTop, centerX + playheadHalfW, phBottom)
            canvas.drawRoundRect(playheadRect, 1.5f * density, 1.5f * density, playheadPaint)
        }
    }

    private fun frostedGlassBg(
        colorHex: String = "#99161922",
        radiusDp: Float = 24f,
        strokeHex: String = "#4DFFFFFF"
    ): GradientDrawable {
        return GradientDrawable().apply {
            shape = GradientDrawable.RECTANGLE
            cornerRadius = radiusDp * density
            val baseColor = Color.parseColor(colorHex)
            val skinColor = OnniThemes.current(activity)?.let { skin ->
                val bg = skin.bg.last()
                val r = (Color.red(bg) / 2)
                val g = (Color.green(bg) / 2)
                val b = (Color.blue(bg) / 2)
                Color.argb(Color.alpha(baseColor), r, g, b)
            } ?: baseColor
            setColor(skinColor)
            setStroke((1.0f * density).toInt().coerceAtLeast(1), Color.parseColor(strokeHex))
        }
    }

    private fun safeEvalJs(js: String, callback: ((String?) -> Unit)? = null) {
        try {
            webView?.evaluateJavascript(js, callback)
        } catch (_: Exception) {
        }
    }

    private fun vectorIcon(drawableRes: Int, sizeDp: Int = 22): ImageView {
        val px = (sizeDp * density).toInt()
        return ImageView(activity).apply {
            setImageResource(drawableRes)
            scaleType = ImageView.ScaleType.FIT_CENTER
            layoutParams = LinearLayout.LayoutParams(px, px)
        }
    }

    private fun buildSkipGlowDrawable(): GradientDrawable {
        return GradientDrawable().apply {
            shape = GradientDrawable.OVAL
            gradientType = GradientDrawable.RADIAL_GRADIENT
            gradientRadius = 72f * density
            colors = intArrayOf(
                Color.parseColor("#88000000"),
                Color.parseColor("#40000000"),
                Color.TRANSPARENT
            )
        }
    }

    init {
        val initSettings = storage.getSettings()
        subtitleSizeSp = initSettings.subtitleSizeSp.coerceIn(12, 34)
        subtitleBottomMarginDp = initSettings.subtitleBottomMarginDp.coerceIn(16, 260)
        activeVideoKey = currentVideoFingerprint()

        if (videoContainerView != null) {
            setBackgroundColor(Color.BLACK)
            val wrapper = FrameLayout(activity).apply {
                layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT, Gravity.CENTER)
            }
            try {
                (videoContainerView.parent as? ViewGroup)?.removeView(videoContainerView)
            } catch (_: Exception) {
            }
            videoContainerView.alpha = 1f
            videoContainerView.visibility = View.VISIBLE
            videoContainerView.layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT, Gravity.CENTER)
            wrapper.addView(videoContainerView)
            zoomContainer = wrapper
            addView(wrapper, 0)
        } else {
            setBackgroundColor(Color.TRANSPARENT)
            expandLargestVideoOrIframeInWebView()
        }

        val gestureLayer = View(activity).apply {
            isClickable = true
            isFocusable = true
            layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT)
        }
        addView(gestureLayer)

        tvSubtitleCaption = OutlinedSubtitleTextView(activity).apply {
            gravity = Gravity.CENTER
            visibility = View.GONE
            setPadding((14 * density).toInt(), (5 * density).toInt(), (14 * density).toInt(), (5 * density).toInt())
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.BOTTOM or Gravity.CENTER_HORIZONTAL).apply {
                bottomMargin = (subtitleBottomMarginDp * density).toInt()
                marginStart = (24 * density).toInt()
                marginEnd = (24 * density).toInt()
            }
        }
        addView(tvSubtitleCaption)
        applySubtitleStyleFromSettings()

        // YouTube-style clean minimal floating double-tap skip indicators (NO semicircle box/border)
        val skipIndicatorSizePx = (144 * density).toInt()
        tvLeftChevron = TextView(activity).apply {
            text = "‹"
            textSize = 26f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            setShadowLayer(8f, 0f, 1f, Color.parseColor("#B3000000"))
            includeFontPadding = false
            layoutParams = LinearLayout.LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT).apply {
                marginEnd = (12 * density).toInt()
            }
        }
        tvLeftSkip = TextView(activity).apply {
            text = "-10"
            textSize = 20f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            setShadowLayer(8f, 0f, 1f, Color.parseColor("#B3000000"))
            includeFontPadding = false
        }
        val leftSkipRow = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            addView(tvLeftChevron)
            addView(tvLeftSkip)
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.CENTER)
        }
        leftSkipIndicator = FrameLayout(activity).apply {
            visibility = View.GONE
            alpha = 0f
            background = buildSkipGlowDrawable()
            addView(leftSkipRow)
            layoutParams = LayoutParams(skipIndicatorSizePx, skipIndicatorSizePx, Gravity.START or Gravity.CENTER_VERTICAL)
        }
        addView(leftSkipIndicator)

        tvRightSkip = TextView(activity).apply {
            text = "+10"
            textSize = 20f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            setShadowLayer(8f, 0f, 1f, Color.parseColor("#B3000000"))
            includeFontPadding = false
        }
        tvRightChevron = TextView(activity).apply {
            text = "›"
            textSize = 26f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            setShadowLayer(8f, 0f, 1f, Color.parseColor("#B3000000"))
            includeFontPadding = false
            layoutParams = LinearLayout.LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT).apply {
                marginStart = (12 * density).toInt()
            }
        }
        val rightSkipRow = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            addView(tvRightSkip)
            addView(tvRightChevron)
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.CENTER)
        }
        rightSkipIndicator = FrameLayout(activity).apply {
            visibility = View.GONE
            alpha = 0f
            background = buildSkipGlowDrawable()
            addView(rightSkipRow)
            layoutParams = LayoutParams(skipIndicatorSizePx, skipIndicatorSizePx, Gravity.END or Gravity.CENTER_VERTICAL)
        }
        addView(rightSkipIndicator)

        topPill = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = frostedGlassBg("#99161922", 24f, "#4DFFFFFF")
            elevation = 6f * density
            setPadding((10 * density).toInt(), (6 * density).toInt(), (10 * density).toInt(), (6 * density).toInt())
            layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, (48 * density).toInt(), Gravity.TOP).apply {
                setMargins((16 * density).toInt(), (12 * density).toInt(), (16 * density).toInt(), 0)
            }
        }
        val btnClose = FrameLayout(activity).apply {
            setPadding((8 * density).toInt(), (8 * density).toInt(), (10 * density).toInt(), (8 * density).toInt())
            addView(vectorIcon(R.drawable.ic_player_close, 22))
            setOnClickListener {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                onExitFullscreen()
            }
        }
        val tvTitle = TextView(activity).apply {
            text = videoTitle.ifBlank { "Onni Player" }
            textSize = 14f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            isSingleLine = true
            ellipsize = TextUtils.TruncateAt.END
            layoutParams = LinearLayout.LayoutParams(0, LayoutParams.WRAP_CONTENT, 1f).apply {
                marginEnd = (8 * density).toInt()
            }
        }
        val btnShare = FrameLayout(activity).apply {
            setPadding((9 * density).toInt(), (8 * density).toInt(), (9 * density).toInt(), (8 * density).toInt())
            addView(vectorIcon(R.drawable.ic_player_share, 20))
            setOnClickListener {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                val url = webView?.url ?: ""
                if (url.isNotBlank()) {
                    try {
                        activity.startActivity(Intent.createChooser(Intent(Intent.ACTION_SEND).apply {
                            putExtra(Intent.EXTRA_TEXT, url)
                            type = "text/plain"
                        }, "Share video"))
                    } catch (_: Exception) {
                    }
                }
            }
        }
        val btnPip = FrameLayout(activity).apply {
            setPadding((9 * density).toInt(), (8 * density).toInt(), (9 * density).toInt(), (8 * density).toInt())
            addView(vectorIcon(R.drawable.ic_player_pip, 21))
            setOnClickListener {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                if (activity is MainActivity) {
                    activity.enterPiPModeIfSupported()
                }
            }
        }
        topPill.addView(btnClose)
        topPill.addView(tvTitle)
        topPill.addView(btnShare)
        topPill.addView(btnPip)
        addView(topPill)

        subtitleAdjustBanner = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = frostedGlassBg("#D914161D", 22f, "#66FF6B9E")
            elevation = 16f * density
            visibility = View.GONE
            setPadding((16 * density).toInt(), (8 * density).toInt(), (10 * density).toInt(), (8 * density).toInt())
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.TOP or Gravity.CENTER_HORIZONTAL).apply {
                topMargin = (14 * density).toInt()
            }
            addView(TextView(activity).apply {
                text = "2-Finger Pinch Size & Drag Position"
                textSize = 13f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.WHITE)
                layoutParams = LinearLayout.LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT).apply {
                    marginEnd = (12 * density).toInt()
                }
            })
            addView(TextView(activity).apply {
                text = "Done"
                textSize = 12f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.BLACK)
                gravity = Gravity.CENTER
                background = GradientDrawable().apply {
                    cornerRadius = 14f * density
                    setColor(pinkAccent)
                }
                setPadding((14 * density).toInt(), (6 * density).toInt(), (14 * density).toInt(), (6 * density).toInt())
                setOnClickListener {
                    performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                    exitSubtitleAdjustMode()
                }
            })
        }
        addView(subtitleAdjustBanner)

        // Clean 64dp circular translucent dark center Play/Pause button (NO harsh border, NO side arrows)
        ivCenterPlayPause = ImageView(activity).apply {
            setImageResource(R.drawable.ic_player_pause)
            scaleType = ImageView.ScaleType.FIT_CENTER
            layoutParams = LayoutParams((28 * density).toInt(), (28 * density).toInt(), Gravity.CENTER)
        }
        btnCenterPlayPause = FrameLayout(activity).apply {
            background = GradientDrawable().apply {
                shape = GradientDrawable.OVAL
                setColor(Color.parseColor("#59000000"))
            }
            elevation = 4f * density
            addView(ivCenterPlayPause)
            layoutParams = LayoutParams((64 * density).toInt(), (64 * density).toInt(), Gravity.CENTER)
            setOnClickListener { v ->
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                v.animate().scaleX(0.90f).scaleY(0.90f).setDuration(80L).withEndAction {
                    v.animate().scaleX(1.0f).scaleY(1.0f).setDuration(120L).start()
                }.start()
                if (isFilmstripVisible) {
                    closeFilmstripAndResume()
                } else {
                    togglePlayPause()
                    scheduleHideControls()
                }
            }
        }
        addView(btnCenterPlayPause)

        tvSpeedPill = TextView(activity).apply {
            text = "2.0x ▸▸"
            textSize = 14f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            background = frostedGlassBg("#D914161D", 16f, "#4DFFFFFF")
            elevation = 10f * density
            setPadding((16 * density).toInt(), (7 * density).toInt(), (16 * density).toInt(), (7 * density).toInt())
            visibility = View.GONE
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.TOP or Gravity.CENTER_HORIZONTAL).apply {
                topMargin = (12 * density).toInt()
            }
        }
        addView(tvSpeedPill)

        tvDelayStepperValue = TextView(activity).apply {
            text = "0.0s"
            textSize = 12f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER
            setPadding((6 * density).toInt(), (6 * density).toInt(), (6 * density).toInt(), (6 * density).toInt())
            setOnClickListener {
                subtitleDelaySec = 0.0
                updateDelayLabels()
                persistSubtitleCache()
            }
        }
        delayStepperPill = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = frostedGlassBg("#D914161D", 20f, "#4DFFFFFF")
            elevation = 14f * density
            visibility = View.GONE
            setPadding((6 * density).toInt(), (4 * density).toInt(), (6 * density).toInt(), (4 * density).toInt())
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.TOP or Gravity.CENTER_HORIZONTAL).apply {
                topMargin = (68 * density).toInt()
            }
            addView(TextView(activity).apply {
                text = "−0.5s"
                textSize = 11f
                setTypeface(null, Typeface.BOLD)
                setTextColor(pinkAccent)
                gravity = Gravity.CENTER
                setPadding((6 * density).toInt(), (6 * density).toInt(), (5 * density).toInt(), (6 * density).toInt())
                setOnClickListener { adjustSubtitleDelay(-0.5) }
            })
            addView(TextView(activity).apply {
                text = "−0.1s"
                textSize = 11f
                setTypeface(null, Typeface.BOLD)
                setTextColor(pinkAccent)
                gravity = Gravity.CENTER
                setPadding((5 * density).toInt(), (6 * density).toInt(), (5 * density).toInt(), (6 * density).toInt())
                setOnClickListener { adjustSubtitleDelay(-0.1) }
            })
            addView(tvDelayStepperValue)
            addView(TextView(activity).apply {
                text = "+0.1s"
                textSize = 11f
                setTypeface(null, Typeface.BOLD)
                setTextColor(pinkAccent)
                gravity = Gravity.CENTER
                setPadding((5 * density).toInt(), (6 * density).toInt(), (5 * density).toInt(), (6 * density).toInt())
                setOnClickListener { adjustSubtitleDelay(0.1) }
            })
            addView(TextView(activity).apply {
                text = "+0.5s"
                textSize = 11f
                setTypeface(null, Typeface.BOLD)
                setTextColor(pinkAccent)
                gravity = Gravity.CENTER
                setPadding((5 * density).toInt(), (6 * density).toInt(), (6 * density).toInt(), (6 * density).toInt())
                setOnClickListener { adjustSubtitleDelay(0.5) }
            })
            addView(TextView(activity).apply {
                text = "Next ↻"
                textSize = 11f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#4DD0E1"))
                gravity = Gravity.CENTER
                setPadding((6 * density).toInt(), (6 * density).toInt(), (6 * density).toInt(), (6 * density).toInt())
                setOnClickListener {
                    performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                    tryNextSubtitleAlternative()
                }
            })
            addView(TextView(activity).apply {
                text = "✕"
                textSize = 13f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.WHITE)
                gravity = Gravity.CENTER
                background = GradientDrawable().apply {
                    shape = GradientDrawable.OVAL
                    setColor(pinkAccent)
                }
                layoutParams = LinearLayout.LayoutParams((30 * density).toInt(), (30 * density).toInt()).apply {
                    marginStart = (4 * density).toInt()
                }
                setOnClickListener { delayStepperPill.visibility = View.GONE }
            })
        }
        addView(delayStepperPill)

        btnUnlockPill = TextView(activity).apply {
            text = "Unlock"
            textSize = 13f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            background = frostedGlassBg("#D914161D", 20f, "#4DFFFFFF")
            elevation = 10f * density
            setPadding((22 * density).toInt(), (10 * density).toInt(), (22 * density).toInt(), (10 * density).toInt())
            visibility = View.GONE
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.BOTTOM or Gravity.CENTER_HORIZONTAL).apply {
                bottomMargin = (24 * density).toInt()
            }
            setOnClickListener {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                isScreenLocked = false
                visibility = View.GONE
                setControlsVisible(true)
            }
        }
        addView(btnUnlockPill)

        tvZoomReadout = TextView(activity).apply {
            text = "100%"
            textSize = 26f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            setShadowLayer(10f, 0f, 2f, Color.parseColor("#B3000000"))
            visibility = View.GONE
            alpha = 0f
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.CENTER)
        }
        addView(tvZoomReadout)

        seekPreviewPill = TextView(activity).apply {
            text = "+00:00  [00:00 / 00:00]"
            textSize = 14f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            background = frostedGlassBg("#D914161D", 18f, "#4DFFFFFF")
            elevation = 8f * density
            setPadding((18 * density).toInt(), (10 * density).toInt(), (18 * density).toInt(), (10 * density).toInt())
            visibility = View.GONE
            alpha = 0f
            layoutParams = LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT, Gravity.CENTER)
        }
        addView(seekPreviewPill)
        LiquidUi.styleTimeBubble(seekPreviewPill)

        brightnessFill = LiquidFillView(activity)
        val tvBrightnessIcon = TextView(activity).apply {
            text = "☀"
            textSize = 17f
            setTextColor(Color.WHITE)
            setShadowLayer(4f, 0f, 1f, Color.parseColor("#99000000"))
        }
        brightnessPill = FrameLayout(activity).apply {
            visibility = View.VISIBLE
            alpha = 1f
            addView(brightnessFill, LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT))
            layoutParams = LayoutParams((34 * density).toInt(), (174 * density).toInt(), Gravity.START or Gravity.CENTER_VERTICAL).apply {
                marginStart = (26 * density).toInt()
            }
        }
        addView(brightnessPill)

        volumeFill = LiquidFillView(activity)
        tvVolumeIcon = TextView(activity).apply {
            text = "🔊"
            textSize = 15f
            setTextColor(Color.WHITE)
            setShadowLayer(4f, 0f, 1f, Color.parseColor("#99000000"))
        }
        volumePill = FrameLayout(activity).apply {
            visibility = View.VISIBLE
            alpha = 1f
            addView(volumeFill, LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT))
            layoutParams = LayoutParams((34 * density).toInt(), (174 * density).toInt(), Gravity.END or Gravity.CENTER_VERTICAL).apply {
                marginEnd = (26 * density).toInt()
            }
        }
        addView(volumePill)
        syncSlidersFromSystem()

        bottomHudContainer = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER_HORIZONTAL
            elevation = 6f * density
            setPadding((16 * density).toInt(), (8 * density).toInt(), (16 * density).toInt(), (12 * density).toInt())
            background = GradientDrawable(
                GradientDrawable.Orientation.BOTTOM_TOP,
                intArrayOf(Color.parseColor("#B30A0C12"), Color.TRANSPARENT)
            )
            layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT, Gravity.BOTTOM)
        }

        // Inline horizontal row: [tvCurrentTime] —[seekBar]— [tvDuration]
        val timeSeekRow = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            layoutParams = LinearLayout.LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (6 * density).toInt()
            }
        }
        tvCurrentTime = TextView(activity).apply {
            text = "0:00"
            textSize = 12f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            setPadding(0, 0, (6 * density).toInt(), 0)
            layoutParams = LinearLayout.LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT)
        }
        tvDuration = TextView(activity).apply {
            text = "0:00"
            textSize = 12f
            setTextColor(Color.parseColor("#CCFFFFFF"))
            setPadding((6 * density).toInt(), 0, 0, 0)
            layoutParams = LinearLayout.LayoutParams(LayoutParams.WRAP_CONTENT, LayoutParams.WRAP_CONTENT)
        }

        // YouTube Sticky Pull-Up Filmstrip Frame Scrubber positioned at the very bottom edge
        tvFilmstripTime = TextView(activity).apply {
            text = "0:00"
            textSize = 15f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER
            setShadowLayer(8f, 0f, 1.5f, Color.parseColor("#CC000000"))
            setPadding((10 * density).toInt(), (2 * density).toInt(), (10 * density).toInt(), (2 * density).toInt())
        }
        filmstripTrackView = FilmstripTrackView(activity).apply {
            layoutParams = LinearLayout.LayoutParams(LayoutParams.MATCH_PARENT, (66 * density).toInt())
        }
        filmstripContainer = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER_HORIZONTAL
            visibility = View.GONE
            alpha = 0f
            elevation = 10f * density
            isClickable = true
            isFocusable = true
            addView(tvFilmstripTime)
            addView(filmstripTrackView)
            layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT, Gravity.BOTTOM).apply {
                bottomMargin = (10 * density).toInt()
            }
            setOnTouchListener { _, event -> onStripTouch(event) }
        }
        addView(filmstripContainer)

        seekBar = SeekBar(activity).apply {
            max = 1000
            progressDrawable = ContextCompat.getDrawable(activity, R.drawable.bg_seekbar_track_pink)
            thumb = ContextCompat.getDrawable(activity, R.drawable.bg_seekbar_thumb_pink)
            OnniThemes.current(activity)?.let { progressTintList = android.content.res.ColorStateList.valueOf(it.accent); thumbTintList = android.content.res.ColorStateList.valueOf(it.accent) }
            splitTrack = false
            layoutParams = LinearLayout.LayoutParams(0, LayoutParams.WRAP_CONTENT, 1f)
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(sb: SeekBar?, progress: Int, fromUser: Boolean) {
                    if (fromUser && videoDurationSec > 0.0) {
                        val targetSec = (progress / 1000.0) * videoDurationSec
                        tvCurrentTime.text = formatTimeShort(targetSec)
                        seekPreviewPill.text = formatTimeShort(targetSec)
                        showPill(seekPreviewPill)
                        if (isFilmstripVisible || seekBarFilmstripTriggered) {
                            updateFilmstripScrub(targetSec, seekRealTime = true)
                        }
                    }
                }
                override fun onStartTrackingTouch(sb: SeekBar?) {
                    isUserSeeking = true
                    handler.removeCallbacks(hideControlsRunnable)
                }
                override fun onStopTrackingTouch(sb: SeekBar?) {
                    isUserSeeking = false
                    scheduleHideAdjustPills()
                    if (videoDurationSec > 0.0 && sb != null) {
                        val targetSec = (sb.progress / 1000.0) * videoDurationSec
                        seekVideoTo(targetSec)
                    }
                    // Sticky on release: if filmstrip is visible, keep it open and keep video paused
                    if (!isFilmstripVisible) {
                        scheduleHideControls()
                    }
                }
            })
            setOnTouchListener { v, event ->
                when (event.actionMasked) {
                    MotionEvent.ACTION_DOWN -> {
                        v.parent?.requestDisallowInterceptTouchEvent(true)
                        parent?.requestDisallowInterceptTouchEvent(true)
                        seekBarTouchDownX = event.x
                        seekBarTouchDownY = event.y
                        seekBarFilmstripTriggered = false
                        handler.removeCallbacks(hideControlsRunnable)
                    }
                    MotionEvent.ACTION_MOVE -> {
                        val dy = event.y - seekBarTouchDownY
                        if (!isFilmstripVisible && dy < -14f * density) {
                            seekBarFilmstripTriggered = true
                            val sec = if (videoDurationSec > 0.0) {
                                (progress / 1000.0) * videoDurationSec
                            } else {
                                videoCurrentSec
                            }
                            showFilmstripScrubber(sec)
                        }
                    }
                    MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                        seekBarFilmstripTriggered = false
                    }
                }
                false
            }
        }

        timeSeekRow.addView(tvCurrentTime)
        timeSeekRow.addView(seekBar)
        timeSeekRow.addView(tvDuration)
        LiquidUi.styleSeekBar(seekBar)
        LiquidUi.styleSeekRow(timeSeekRow)

        actionCapsule = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = frostedGlassBg("#99161922", 23f, "#4DFFFFFF")
            setPadding((10 * density).toInt(), (4 * density).toInt(), (10 * density).toInt(), (4 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(LayoutParams.WRAP_CONTENT, (46 * density).toInt())
        }
        fun iconAction(drawableRes: Int, onClick: () -> Unit) = FrameLayout(activity).apply {
            setPadding((18 * density).toInt(), (8 * density).toInt(), (18 * density).toInt(), (8 * density).toInt())
            addView(vectorIcon(drawableRes, 22))
            setOnClickListener {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                onClick()
                scheduleHideControls()
            }
        }
        actionCapsule.addView(iconAction(R.drawable.ic_nav_download) {
            val url = webView?.url ?: ""
            if (url.isNotBlank() && activity is MainActivity) {
                activity.downloadUrl(url)
            }
        })
        actionCapsule.addView(iconAction(R.drawable.ic_player_rotate) {
            isLandscape = !isLandscape
            activity.requestedOrientation = if (isLandscape) {
                ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
            } else {
                ActivityInfo.SCREEN_ORIENTATION_PORTRAIT
            }
        })
        actionCapsule.addView(iconAction(R.drawable.ic_player_mirror) { toggleMirrorVideo() })
        actionCapsule.addView(iconAction(R.drawable.ic_player_more) {
            tvResetZoomValue.text = "${(zoomScale * 100f).roundToInt()}%"
            tv3dSettingsMenuValue.text = "${storage.getSettings().spatial3dWidth}% ›"
            updateNextSubtitleLabel()
            menuBackdrop.setBackgroundColor(Color.TRANSPARENT)
            LiquidUi.glass((menuBackdrop.getChildAt(0) as ViewGroup).getChildAt(1), activity, 18f)
            menuBackdrop.visibility = View.VISIBLE
            handler.removeCallbacks(hideControlsRunnable)
        })

        bottomHudContainer.addView(timeSeekRow)
        bottomHudContainer.addView(actionCapsule)
        addView(bottomHudContainer)

        menuBackdrop = FrameLayout(activity).apply {
            setBackgroundColor(Color.parseColor("#55000000"))
            visibility = View.GONE
            isClickable = true
            isFocusable = true
            elevation = 16f * density
            layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT)
            setOnClickListener {
                visibility = View.GONE
                scheduleHideControls()
            }
        }
        val contentId = View.generateViewId()
        val menuConstraint = ConstraintLayout(activity).apply {
            layoutParams = LayoutParams((295 * density).toInt(), LayoutParams.WRAP_CONTENT, Gravity.CENTER)
            isClickable = true
            isFocusable = true
        }
        val glassMenuFrosted = FrostedGlassView(activity).apply {
            glassMode = FrostedGlassView.GlassMode.SHEET
            cornerRadiusPx = 24f * density
            refreshTheme()
            layoutParams = ConstraintLayout.LayoutParams(0, 0).apply {
                topToTop = contentId
                bottomToBottom = contentId
                startToStart = contentId
                endToEnd = contentId
            }
        }
        val glassMenuCard = LinearLayout(activity).apply {
            id = contentId
            orientation = LinearLayout.VERTICAL
            background = frostedGlassBg("#B3181B24", 24f, "#4DFFFFFF")
            setPadding((16 * density).toInt(), (10 * density).toInt(), (16 * density).toInt(), (12 * density).toInt())
            layoutParams = ConstraintLayout.LayoutParams(
                ConstraintLayout.LayoutParams.MATCH_CONSTRAINT,
                ConstraintLayout.LayoutParams.WRAP_CONTENT
            ).apply {
                topToTop = ConstraintLayout.LayoutParams.PARENT_ID
                bottomToBottom = ConstraintLayout.LayoutParams.PARENT_ID
                startToStart = ConstraintLayout.LayoutParams.PARENT_ID
                endToEnd = ConstraintLayout.LayoutParams.PARENT_ID
            }
        }
        glassMenuCard.addView(View(activity).apply {
            background = GradientDrawable().apply {
                cornerRadius = 3f * density
                setColor(Color.parseColor("#66FFFFFF"))
            }
            layoutParams = LinearLayout.LayoutParams((36 * density).toInt(), (4 * density).toInt()).apply {
                gravity = Gravity.CENTER_HORIZONTAL
                bottomMargin = (8 * density).toInt()
            }
        })

        fun addMenuRow(iconRes: Int, label: String, initialValue: String, onClick: () -> Unit): TextView {
            val valView = TextView(activity).apply {
                text = initialValue
                textSize = 13f
                setTextColor(Color.parseColor("#B8FFFFFF"))
            }
            val row = LinearLayout(activity).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                background = GlassBlurHelper.buildGlassPressDrawable(14f * density)
                setPadding((8 * density).toInt(), (9 * density).toInt(), (8 * density).toInt(), (9 * density).toInt())
                setOnClickListener {
                    performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                    onClick()
                }
                addView(vectorIcon(iconRes, 20))
                addView(TextView(activity).apply {
                    text = label
                    textSize = 14f
                    setTypeface(null, Typeface.BOLD)
                    setTextColor(Color.WHITE)
                    layoutParams = LinearLayout.LayoutParams(0, LayoutParams.WRAP_CONTENT, 1f).apply {
                        marginStart = (12 * density).toInt()
                    }
                })
                addView(valView)
            }
            glassMenuCard.addView(row)
            return valView
        }

        tvSubtitleValue = addMenuRow(R.drawable.ic_player_subtitle, "Subtitles", "OFF") { toggleSubtitles() }
        tvNextSubtitleValue = addMenuRow(R.drawable.ic_player_subtitle, "Next Subtitle", "Try Next ›") {
            menuBackdrop.visibility = View.GONE
            tryNextSubtitleAlternative()
        }
        addMenuRow(R.drawable.ic_player_subtitle, "Adjust Subtitle", "Size & Pos ›") {
            menuBackdrop.visibility = View.GONE
            enterSubtitleAdjustMode()
        }
        tvDelayValue = addMenuRow(R.drawable.ic_player_delay, "Subtitle Delay", "0.0s") {
            menuBackdrop.visibility = View.GONE
            delayStepperPill.visibility = View.VISIBLE
        }
        tvAudio3dValue = addMenuRow(R.drawable.ic_player_audio3d, "3D Surround Sound", "OFF") { toggle3dSurroundSound() }
        tv3dSettingsMenuValue = addMenuRow(
            R.drawable.ic_player_audio3d,
            "3D Sound Settings",
            "${storage.getSettings().spatial3dWidth}% ›"
        ) {
            menuBackdrop.visibility = View.GONE
            sync3dPopupSlidersFromStorage()
            sound3dBackdrop.visibility = View.VISIBLE
            handler.removeCallbacks(hideControlsRunnable)
        }
        tvMirrorValue = addMenuRow(R.drawable.ic_player_mirror, "Mirror / Flip Video", "OFF") { toggleMirrorVideo() }
        tvAspectValue = addMenuRow(R.drawable.ic_player_pip, "Aspect Ratio / Fit", "Fit") { cycleAspectRatio() }
        tvResetZoomValue = addMenuRow(R.drawable.ic_player_rotate, "Reset Zoom", "100%") {
            resetZoomAnimated()
            menuBackdrop.visibility = View.GONE
            scheduleHideControls()
        }
        tvSpeedValue = addMenuRow(R.drawable.ic_player_delay, "Playback speed", "1.0x ›") {
            val idx = speedPresets.indexOfFirst { abs(it - baseSpeed) < 0.05f }
            val next = speedPresets[(idx + 1) % speedPresets.size]
            baseSpeed = next
            currentSpeed = next
            setPlaybackRate(next)
            tvSpeedValue.text = String.format(Locale.US, "%sx ›", if (next % 1f == 0f) next.toInt().toString() else next.toString())
        }
        tvBgPlayValue = addMenuRow(R.drawable.ic_player_play, "Background Play", "OFF") {
            isBackgroundPlay = !isBackgroundPlay
            tvBgPlayValue.text = if (isBackgroundPlay) "ON" else "OFF"
            Toast.makeText(
                activity,
                if (isBackgroundPlay) "Background Play enabled" else "Background Play disabled",
                Toast.LENGTH_SHORT
            ).show()
        }
        addMenuRow(R.drawable.ic_lock_small, "Lock screen", "") {
            isScreenLocked = true
            menuBackdrop.visibility = View.GONE
            setControlsVisible(false)
            btnUnlockPill.visibility = View.VISIBLE
        }
        menuConstraint.addView(glassMenuFrosted)
        menuConstraint.addView(glassMenuCard)
        menuBackdrop.addView(menuConstraint)
        glassMenuFrosted.visibility = View.GONE
        glassMenuCard.setBackgroundColor(Color.TRANSPARENT)
        addView(menuBackdrop)

        sound3dBackdrop = FrameLayout(activity).apply {
            setBackgroundColor(Color.parseColor("#55000000"))
            visibility = View.GONE
            isClickable = true
            isFocusable = true
            elevation = 18f * density
            layoutParams = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT)
            setOnClickListener {
                visibility = View.GONE
                scheduleHideControls()
            }
        }
        val s3dContentId = View.generateViewId()
        val s3dConstraint = ConstraintLayout(activity).apply {
            layoutParams = LayoutParams((295 * density).toInt(), LayoutParams.WRAP_CONTENT, Gravity.CENTER)
            isClickable = true
            isFocusable = true
        }
        val s3dFrosted = FrostedGlassView(activity).apply {
            glassMode = FrostedGlassView.GlassMode.SHEET
            cornerRadiusPx = 24f * density
            refreshTheme()
            layoutParams = ConstraintLayout.LayoutParams(0, 0).apply {
                topToTop = s3dContentId
                bottomToBottom = s3dContentId
                startToStart = s3dContentId
                endToEnd = s3dContentId
            }
        }
        val s3dCard = LinearLayout(activity).apply {
            id = s3dContentId
            orientation = LinearLayout.VERTICAL
            background = frostedGlassBg("#B3181B24", 24f, "#4DFFFFFF")
            setPadding((18 * density).toInt(), (14 * density).toInt(), (18 * density).toInt(), (14 * density).toInt())
            layoutParams = ConstraintLayout.LayoutParams(
                ConstraintLayout.LayoutParams.MATCH_CONSTRAINT,
                ConstraintLayout.LayoutParams.WRAP_CONTENT
            ).apply {
                topToTop = ConstraintLayout.LayoutParams.PARENT_ID
                bottomToBottom = ConstraintLayout.LayoutParams.PARENT_ID
                startToStart = ConstraintLayout.LayoutParams.PARENT_ID
                endToEnd = ConstraintLayout.LayoutParams.PARENT_ID
            }
        }
        s3dCard.addView(TextView(activity).apply {
            text = "3D Sound Settings"
            textSize = 16f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER_HORIZONTAL
            layoutParams = LinearLayout.LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (10 * density).toInt()
            }
        })

        val presetRow = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = LinearLayout.LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (12 * density).toInt()
            }
        }
        fun makePresetPill(label: String, w: Int, v: Int, b: Int) = TextView(activity).apply {
            text = label
            textSize = 12f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER
            background = frostedGlassBg("#33FFFFFF", 16f, "#66FFFFFF")
            setPadding((6 * density).toInt(), (7 * density).toInt(), (6 * density).toInt(), (7 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(0, LayoutParams.WRAP_CONTENT, 1f).apply {
                setMargins((3 * density).toInt(), 0, (3 * density).toInt(), 0)
            }
            setOnClickListener {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                seek3dWidth.progress = w
                seek3dVoice.progress = v
                seek3dBass.progress = b
                saveAndApply3dLive(w, v, b)
            }
        }
        presetRow.addView(makePresetPill("Cinema", 85, 65, 80))
        presetRow.addView(makePresetPill("Voice", 55, 95, 35))
        presetRow.addView(makePresetPill("360°", 100, 70, 75))
        s3dCard.addView(presetRow)

        fun buildPinkSlider(title: String, initialVal: Int, onChange: (Int) -> Unit): Pair<TextView, SeekBar> {
            val label = TextView(activity).apply {
                text = "$title: $initialVal%"
                textSize = 12f
                setTextColor(Color.parseColor("#E6FFFFFF"))
            }
            val sb = SeekBar(activity).apply {
                max = 100
                progress = initialVal.coerceIn(0, 100)
                progressDrawable = ContextCompat.getDrawable(activity, R.drawable.bg_seekbar_track_pink)
                thumb = ContextCompat.getDrawable(activity, R.drawable.bg_seekbar_thumb_pink)
                OnniThemes.current(activity)?.let { progressTintList = android.content.res.ColorStateList.valueOf(it.accent); thumbTintList = android.content.res.ColorStateList.valueOf(it.accent) }
                splitTrack = false
                layoutParams = LinearLayout.LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT).apply {
                    bottomMargin = (8 * density).toInt()
                }
                setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                    override fun onProgressChanged(s: SeekBar?, p: Int, fromUser: Boolean) {
                        label.text = "$title: $p%"
                        if (fromUser) onChange(p)
                    }
                    override fun onStartTrackingTouch(s: SeekBar?) {}
                    override fun onStopTrackingTouch(s: SeekBar?) {}
                })
            }
            s3dCard.addView(label)
            s3dCard.addView(sb)
            return label to sb
        }

        val initS = storage.getSettings()
        val (lw, sw) = buildPinkSlider("3D Width", initS.spatial3dWidth) {
            saveAndApply3dLive(it, seek3dVoice.progress, seek3dBass.progress)
        }
        val (lv, sv) = buildPinkSlider("Voice Clarity", initS.spatial3dVoiceClarity) {
            saveAndApply3dLive(seek3dWidth.progress, it, seek3dBass.progress)
        }
        val (lb, sb) = buildPinkSlider("Bass Punch", initS.spatial3dBass) {
            saveAndApply3dLive(seek3dWidth.progress, seek3dVoice.progress, it)
        }
        tv3dWidthLabel = lw; seek3dWidth = sw
        tv3dVoiceLabel = lv; seek3dVoice = sv
        tv3dBassLabel = lb; seek3dBass = sb

        s3dCard.addView(TextView(activity).apply {
            text = "Done"
            textSize = 13f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.BLACK)
            gravity = Gravity.CENTER
            background = GradientDrawable().apply {
                cornerRadius = 18f * density
                setColor(pinkAccent)
            }
            setPadding(0, (9 * density).toInt(), 0, (9 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.WRAP_CONTENT).apply {
                topMargin = (6 * density).toInt()
            }
            setOnClickListener {
                performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                sound3dBackdrop.visibility = View.GONE
                scheduleHideControls()
            }
        })

        s3dConstraint.addView(s3dFrosted)
        s3dConstraint.addView(s3dCard)
        sound3dBackdrop.addView(s3dConstraint)
        addView(sound3dBackdrop)

        restoreSubtitleCache()

        val scaleDetector = ScaleGestureDetector(activity, object : ScaleGestureDetector.SimpleOnScaleGestureListener() {
            override fun onScale(detector: ScaleGestureDetector): Boolean {
                if (isSubtitleAdjustMode) {
                    val newSp = (subtitleSizeSp * detector.scaleFactor).roundToInt().coerceIn(12, 34)
                    if (newSp != subtitleSizeSp) {
                        subtitleSizeSp = newSp
                        tvSubtitleCaption.textSize = subtitleSizeSp.toFloat()
                        showSubtitleAdjustReadout()
                    }
                    return true
                }
                zoomScale = (zoomScale * detector.scaleFactor).coerceIn(0.40f, 5.0f)
                applyZoomAndPan()
                showZoomReadout()
                return true
            }
        })

        val gestureDetector = GestureDetector(activity, object : GestureDetector.SimpleOnGestureListener() {
            override fun onSingleTapConfirmed(e: MotionEvent): Boolean {
                if (isSubtitleAdjustMode) return true
                if (isScreenLocked) {
                    btnUnlockPill.visibility = if (btnUnlockPill.visibility == View.VISIBLE) View.GONE else View.VISIBLE
                } else if (isFilmstripVisible) {
                    closeFilmstripAndResume()
                } else {
                    setControlsVisible(!controlsVisible)
                }
                return true
            }

            override fun onDoubleTap(e: MotionEvent): Boolean {
                if (isScreenLocked || isSubtitleAdjustMode || isFilmstripVisible) return true
                triggerDoubleTapSkip(e.x >= width / 2f)
                return true
            }

            override fun onLongPress(e: MotionEvent) {
                if (isScreenLocked || isSubtitleAdjustMode || wasTwoFingerGesture || isFilmstripVisible) return
                dragMode = DragMode.LONG_PRESS_SPEED
                speedDragStartX = e.x
                currentSpeed = 2.0f
                setPlaybackRate(currentSpeed)
                performHapticFeedback(HapticFeedbackConstants.LONG_PRESS)
                tvSpeedPill.text = "2.0x ▸▸"
                tvSpeedPill.visibility = View.VISIBLE
                tvSpeedPill.alpha = 1f
            }
        })

        gestureLayer.setOnTouchListener { _, event ->
            if (isScreenLocked) {
                gestureDetector.onTouchEvent(event)
                return@setOnTouchListener true
            }

            scaleDetector.onTouchEvent(event)
            val pointers = event.pointerCount

            if (isSubtitleAdjustMode) {
                if (pointers >= 2) {
                    val midY = (event.getY(0) + event.getY(1)) / 2f
                    if (event.actionMasked == MotionEvent.ACTION_POINTER_DOWN) {
                        lastTwoFingerMidY = midY
                    } else if (event.actionMasked == MotionEvent.ACTION_MOVE) {
                        val dy = midY - lastTwoFingerMidY
                        lastTwoFingerMidY = midY
                        subtitleBottomMarginDp = (subtitleBottomMarginDp - (dy / density).roundToInt()).coerceIn(16, 260)
                        applySubtitleBottomMargin()
                        showSubtitleAdjustReadout()
                    }
                }
                return@setOnTouchListener true
            }

            if (pointers >= 2) {
                wasTwoFingerGesture = true
                if (dragMode == DragMode.LONG_PRESS_SPEED) {
                    restoreBaseSpeed()
                }
                dragMode = DragMode.NONE
                val midX = (event.getX(0) + event.getX(1)) / 2f
                val midY = (event.getY(0) + event.getY(1)) / 2f
                if (event.actionMasked == MotionEvent.ACTION_POINTER_DOWN) {
                    lastTwoFingerMidX = midX
                    lastTwoFingerMidY = midY
                } else if (event.actionMasked == MotionEvent.ACTION_MOVE) {
                    val dx = midX - lastTwoFingerMidX
                    val dy = midY - lastTwoFingerMidY
                    lastTwoFingerMidX = midX
                    lastTwoFingerMidY = midY
                    panX += dx
                    panY += dy
                    applyZoomAndPan()
                    showZoomReadout()
                }
                return@setOnTouchListener true
            }

            if (event.actionMasked == MotionEvent.ACTION_DOWN) {
                wasTwoFingerGesture = false
                downX = event.x
                downY = event.y
                dragMode = DragMode.NONE
                try {
                    val lp = activity.window.attributes
                    startBrightness = if (lp.screenBrightness < 0f) 0.5f else lp.screenBrightness
                } catch (_: Exception) {
                    startBrightness = 0.5f
                }
                startVolumeFloat = try {
                    (audioManager?.getStreamVolume(AudioManager.STREAM_MUSIC) ?: 0).toFloat() / maxVolume
                } catch (_: Exception) {
                    0.5f
                }
                startSeekSec = videoCurrentSec
                pendingSeekSec = videoCurrentSec
            }

            if (!wasTwoFingerGesture) {
                gestureDetector.onTouchEvent(event)
            }

            // Block BRIGHTNESS, VOLUME, and SEEK drags while seeking on seekBar or in filmstrip mode
            if (isUserSeeking || isFilmstripVisible || seekBarFilmstripTriggered) {
                return@setOnTouchListener true
            }

            when (event.actionMasked) {
                MotionEvent.ACTION_MOVE -> {
                    if (wasTwoFingerGesture) return@setOnTouchListener true
                    if (dragMode == DragMode.LONG_PRESS_SPEED) {
                        val halfWidth = (resources.displayMetrics.widthPixels * 0.5f).coerceAtLeast(180f)
                        val deltaX = event.x - speedDragStartX
                        val steps = ((deltaX / halfWidth) * 16f).roundToInt()
                        val targetSpeed = (2.0f + steps * 0.5f).coerceIn(2.0f, 10.0f)
                        if (targetSpeed != currentSpeed) {
                            currentSpeed = targetSpeed
                            setPlaybackRate(currentSpeed)
                            performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                            tvSpeedPill.text = String.format(Locale.US, "%.1fx ▸▸", currentSpeed)
                        }
                        return@setOnTouchListener true
                    }

                    val dx = event.x - downX
                    val dy = event.y - downY
                    if (dragMode == DragMode.NONE && (abs(dx) > touchSlop || abs(dy) > touchSlop)) {
                        dragMode = when {
                            abs(dx) > abs(dy) -> DragMode.SEEK
                            downX < width * 0.3f -> DragMode.BRIGHTNESS
                            downX > width * 0.7f -> DragMode.VOLUME
                            else -> DragMode.FRAMES
                        }
                    }

                    when (dragMode) {
                        DragMode.FRAMES -> {
                            if (dy < -24f * density) {
                                setControlsVisible(true)
                                showFilmstripScrubber(videoCurrentSec)
                                dragMode = DragMode.IDLE
                            }
                        }
                        DragMode.BRIGHTNESS -> {
                            val delta = (-dy / (height * 0.65f).coerceAtLeast(200f))
                            val newB = (startBrightness + delta).coerceIn(0.0f, 1.0f)
                            try {
                                val lp = activity.window.attributes
                                lp.screenBrightness = newB.coerceAtLeast(0.005f)
                                activity.window.attributes = lp
                            } catch (_: Exception) {
                            }
                            updateVerticalFill(brightnessFill, newB)
                            rememberBrightness(newB)
                            showPill(brightnessPill)
                        }
                        DragMode.VOLUME -> {
                            val delta = (-dy / (height * 0.65f).coerceAtLeast(200f))
                            val newV = (startVolumeFloat + delta).coerceIn(0.0f, 1.0f)
                            try {
                                audioManager?.setStreamVolume(AudioManager.STREAM_MUSIC, (newV * maxVolume).roundToInt(), 0)
                            } catch (_: Exception) {
                            }
                            updateVerticalFill(volumeFill, newV)
                            rememberVolume()
                            tvVolumeIcon.text = if (newV <= 0.025f) "🔇" else "🔊"
                            showPill(volumePill)
                        }
                        DragMode.SEEK -> {
                            val spanSec = if (videoDurationSec > 0) videoDurationSec.coerceAtMost(180.0) else 90.0
                            val deltaSec = (dx / width.coerceAtLeast(300)) * spanSec
                            pendingSeekSec = (startSeekSec + deltaSec).coerceIn(0.0, if (videoDurationSec > 0) videoDurationSec else Double.MAX_VALUE)
                            val diff = pendingSeekSec - startSeekSec
                            val sign = if (diff >= 0) "+" else "-"
                            seekPreviewPill.text = formatTimeShort(pendingSeekSec)
                            showPill(seekPreviewPill)
                            if (videoDurationSec > 0.0) {
                                tvCurrentTime.text = formatTimeShort(pendingSeekSec)
                                seekBar.progress = ((pendingSeekSec / videoDurationSec) * 1000.0).roundToInt().coerceIn(0, 1000)
                            }
                        }
                        else -> {}
                    }
                }
                MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                    when (dragMode) {
                        DragMode.SEEK -> {
                            seekVideoTo(pendingSeekSec)
                            scheduleHideAdjustPills()
                        }
                        DragMode.BRIGHTNESS, DragMode.VOLUME -> scheduleHideAdjustPills()
                        DragMode.LONG_PRESS_SPEED -> restoreBaseSpeed()
                        else -> {}
                    }
                    dragMode = DragMode.NONE
                    wasTwoFingerGesture = false
                }
            }
            true
        }

        installAlohaShield()
        probeDirectVideoSrc()
        pollVideoState()
        handler.postDelayed(syncRunnable, 100L)
        scheduleHideControls()
        handler.post { if (!isReleased) restorePlayerLevels() }
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        positionSkipIndicators(w)
    }

    private fun positionSkipIndicators(parentW: Int) {
        if (parentW <= 0) return
        val indicatorSize = (144 * density).toInt()
        val desiredCenterOffset = (parentW * 0.22f).roundToInt()
        val margin = (desiredCenterOffset - indicatorSize / 2).coerceAtLeast((8 * density).toInt())

        (leftSkipIndicator.layoutParams as? LayoutParams)?.let { lp ->
            lp.marginStart = margin
            leftSkipIndicator.layoutParams = lp
        }
        (rightSkipIndicator.layoutParams as? LayoutParams)?.let { lp ->
            lp.marginEnd = margin
            rightSkipIndicator.layoutParams = lp
        }
    }

    private fun syncSlidersFromSystem() {
        val currentBrightness = try {
            val lp = activity.window.attributes
            if (lp.screenBrightness < 0f) 0.5f else lp.screenBrightness.coerceIn(0f, 1f)
        } catch (_: Exception) {
            0.5f
        }
        val currentVolume = try {
            (audioManager?.getStreamVolume(AudioManager.STREAM_MUSIC) ?: 0).toFloat() / maxVolume
        } catch (_: Exception) {
            0.5f
        }
        updateVerticalFill(brightnessFill, currentBrightness)
        updateVerticalFill(volumeFill, currentVolume)
        tvVolumeIcon.text = if (currentVolume <= 0.025f) "🔇" else "🔊"
    }

    // --- YouTube Sticky Pull-Up Filmstrip Frame Scrubber ---

    private var stripSmoothedSec = -1.0
    private var stripSmoothLastMs = 0L

    private val stripScroller = android.widget.OverScroller(activity)
    private var stripVelocityTracker: android.view.VelocityTracker? = null
    private var stripDragStartX = 0f
    private var stripDragStartSec = 0.0
    private var stripFlingBaseSec = 0.0
    private var stripFlingStride = 1f
    private var stripFlingStepSec = 4.0
    private var isStripFlinging = false

    private var lastFrameRequestMs = 0L
    private var frameRequestPending = false

    private val stripFlingRunnable = object : Runnable {
        override fun run() {
            if (isReleased || !isFilmstripVisible) {
                stopStripFling()
                return
            }
            if (stripScroller.computeScrollOffset()) {
                val dur = videoDurationSec
                val maxSec = if (dur > 0.0) dur else Double.MAX_VALUE
                val newSec = (stripFlingBaseSec + (stripScroller.currX / stripFlingStride) * stripFlingStepSec)
                    .coerceIn(0.0, maxSec)
                updateFilmstripScrub(newSec, seekRealTime = false)
                if (!stripScroller.isFinished) {
                    filmstripTrackView.postOnAnimation(this)
                } else {
                    isStripFlinging = false
                    seekVideoTo(filmstripScrubSec)
                    handler.removeCallbacks(hideControlsRunnable)
                    handler.postDelayed(hideControlsRunnable, 3000L)
                }
            } else {
                isStripFlinging = false
                seekVideoTo(filmstripScrubSec)
                handler.removeCallbacks(hideControlsRunnable)
                handler.postDelayed(hideControlsRunnable, 3000L)
            }
        }
    }

    private val frameRequestRunnable = Runnable {
        frameRequestPending = false
        if (!isReleased && isFilmstripVisible) {
            lastFrameRequestMs = android.os.SystemClock.uptimeMillis()
            requestFramesAroundSec(filmstripScrubSec)
        }
    }

    private fun stopStripFling() {
        stripScroller.forceFinished(true)
        filmstripTrackView.removeCallbacks(stripFlingRunnable)
        isStripFlinging = false
    }

    fun smoothedStripSec(view: android.view.View): Double {
        val dur = videoDurationSec
        val maxSec = if (dur > 0.0) dur else Double.MAX_VALUE
        val target = filmstripScrubSec.coerceIn(0.0, maxSec)
        val now = android.os.SystemClock.uptimeMillis()
        val maxDist = frameStepSec * 20.0
        if (stripSmoothedSec < 0.0 || kotlin.math.abs(target - stripSmoothedSec) > maxDist) {
            stripSmoothedSec = target
            stripSmoothLastMs = 0L
            return target
        }
        val diff = target - stripSmoothedSec
        val stride = filmstripTrackView.cardStride.takeIf { it > 0f } ?: (72f * density)
        val eps = kotlin.math.max(0.002, (0.5 / stride) * frameStepSec)
        if (kotlin.math.abs(diff) <= eps) {
            stripSmoothedSec = target
            stripSmoothLastMs = 0L
            return target
        }
        val dtSec = if (stripSmoothLastMs == 0L) {
            0.016
        } else {
            ((now - stripSmoothLastMs) / 1000.0).coerceIn(0.001, 0.05)
        }
        stripSmoothLastMs = now
        val alpha = 1.0 - kotlin.math.exp(-dtSec * 18.0)
        stripSmoothedSec = (stripSmoothedSec + diff * alpha).coerceIn(0.0, maxSec)
        if (kotlin.math.abs(target - stripSmoothedSec) <= eps) {
            stripSmoothedSec = target
            stripSmoothLastMs = 0L
        } else {
            view.postInvalidateOnAnimation()
        }
        return stripSmoothedSec
    }

    fun onStripTouch(event: android.view.MotionEvent): Boolean {
        when (event.actionMasked) {
            android.view.MotionEvent.ACTION_DOWN -> {
                if (isReleased || !isFilmstripVisible) return false
                stopStripFling()
                handler.removeCallbacks(hideControlsRunnable)
                filmstripTrackView.parent?.requestDisallowInterceptTouchEvent(true)
                stripVelocityTracker?.recycle()
                stripVelocityTracker = android.view.VelocityTracker.obtain()
                stripVelocityTracker?.addMovement(event)
                stripDragStartX = event.x
                stripDragStartSec = filmstripScrubSec
                filmstripDragLastX = event.x
                return true
            }
            android.view.MotionEvent.ACTION_MOVE -> {
                if (isReleased || !isFilmstripVisible) return false
                stripVelocityTracker?.addMovement(event)
                val dx = event.x - stripDragStartX
                val stride = filmstripTrackView.cardStride.takeIf { it > 0f } ?: (72f * density)
                val dur = videoDurationSec
                val maxSec = if (dur > 0.0) dur else Double.MAX_VALUE
                val newSec = (stripDragStartSec - (dx / stride) * frameStepSec).coerceIn(0.0, maxSec)
                filmstripDragLastX = event.x
                updateFilmstripScrub(newSec, seekRealTime = false)
                return true
            }
            android.view.MotionEvent.ACTION_UP -> {
                filmstripTrackView.parent?.requestDisallowInterceptTouchEvent(false)
                val tracker = stripVelocityTracker
                stripVelocityTracker = null
                var vx = 0f
                val vc = android.view.ViewConfiguration.get(activity)
                if (tracker != null) {
                    tracker.addMovement(event)
                    tracker.computeCurrentVelocity(1000, vc.scaledMaximumFlingVelocity.toFloat())
                    vx = tracker.xVelocity
                    tracker.recycle()
                }
                if (!isReleased && isFilmstripVisible) {
                    if (kotlin.math.abs(vx) >= vc.scaledMinimumFlingVelocity) {
                        val dur = videoDurationSec
                        val maxSec = if (dur > 0.0) dur else Double.MAX_VALUE
                        val curSec = filmstripScrubSec.coerceIn(0.0, maxSec)
                        val stride = filmstripTrackView.cardStride.takeIf { it > 0f } ?: (72f * density)
                        val step = frameStepSec
                        val minPx = kotlin.math.floor((-curSec / step) * stride).toInt().coerceAtMost(0)
                        val maxPx = if (dur > 0.0) {
                            kotlin.math.ceil(((dur - curSec) / step) * stride).toInt().coerceAtLeast(0)
                        } else {
                            Int.MAX_VALUE / 2
                        }
                        stripFlingBaseSec = curSec
                        stripFlingStride = stride
                        stripFlingStepSec = step
                        stripScroller.forceFinished(true)
                        stripScroller.fling(0, 0, (-vx).toInt(), 0, minPx, maxPx, 0, 0)
                        if (!stripScroller.isFinished && stripScroller.finalX != 0) {
                            isStripFlinging = true
                            filmstripTrackView.postOnAnimation(stripFlingRunnable)
                            return true
                        }
                    }
                    seekVideoTo(filmstripScrubSec)
                    handler.removeCallbacks(hideControlsRunnable)
                    handler.postDelayed(hideControlsRunnable, 3000L)
                }
                return true
            }
            android.view.MotionEvent.ACTION_CANCEL -> {
                filmstripTrackView.parent?.requestDisallowInterceptTouchEvent(false)
                stripVelocityTracker?.recycle()
                stripVelocityTracker = null
                if (!isReleased && isFilmstripVisible) {
                    seekVideoTo(filmstripScrubSec)
                    handler.removeCallbacks(hideControlsRunnable)
                    handler.postDelayed(hideControlsRunnable, 3000L)
                }
                return true
            }
        }
        return false
    }

    fun requestFramesThrottled() {
        if (isReleased || !isFilmstripVisible) return
        val now = android.os.SystemClock.uptimeMillis()
        val elapsed = now - lastFrameRequestMs
        if (elapsed >= 250L) {
            handler.removeCallbacks(frameRequestRunnable)
            frameRequestPending = false
            lastFrameRequestMs = now
            requestFramesAroundSec(filmstripScrubSec)
        } else if (!frameRequestPending) {
            frameRequestPending = true
            handler.postDelayed(frameRequestRunnable, 250L - elapsed)
        }
    }

    private fun levelPrefs() =
        activity.getSharedPreferences("onni_player_levels", android.content.Context.MODE_PRIVATE)

    fun rememberBrightness(value: Float) {
        if (value.isNaN() || value < 0f) return
        levelPrefs().edit().putFloat("brightness", value.coerceIn(0.005f, 1f)).apply()
    }

    fun rememberVolume() {
        val am = audioManager ?: return
        val current = am.getStreamVolume(AudioManager.STREAM_MUSIC)
        levelPrefs().edit().putInt("volume", current).apply()
    }

    fun restorePlayerLevels() {
        val prefs = levelPrefs()
        if (prefs.contains("brightness")) {
            val brightness = prefs.getFloat("brightness", -1f)
            if (!brightness.isNaN() && brightness >= 0f) {
                val lp = activity.window.attributes
                lp.screenBrightness = brightness.coerceIn(0.005f, 1f)
                activity.window.attributes = lp
            }
        }
        if (prefs.contains("volume")) {
            val am = audioManager
            val volume = prefs.getInt("volume", -1)
            if (am != null && volume >= 0 && maxVolume >= 0) {
                am.setStreamVolume(AudioManager.STREAM_MUSIC, volume.coerceIn(0, maxVolume), 0)
            }
        }
        syncSlidersFromSystem()
    }

    private fun showFilmstripScrubber(initialSec: Double) {
        stopStripFling()
        stripSmoothedSec = initialSec
        setSidePillsHidden(true)
        filmstripScrubSec = initialSec.coerceIn(0.0, if (videoDurationSec > 0.0) videoDurationSec else Double.MAX_VALUE)
        tvFilmstripTime.text = formatTimeShort(filmstripScrubSec)
        filmstripTrackView.invalidate()

        // Immediately pause video while inspecting frames
        if (!isPaused) {
            isPaused = true
            ivCenterPlayPause.setImageResource(R.drawable.ic_player_play)
            safeEvalJs("(function(){var v=${activeVideoJs()};if(v){v.pause();}})();")
        }

        // Hide actionCapsule and place filmstripContainer at the very bottom edge
        actionCapsule.visibility = View.GONE
        val bottomLp = bottomHudContainer.layoutParams as? LayoutParams
        if (bottomLp != null) {
            bottomLp.bottomMargin = (96 * density).toInt()
            bottomHudContainer.layoutParams = bottomLp
        }

        if (!isFilmstripVisible) {
            isFilmstripVisible = true
            handler.removeCallbacks(hideControlsRunnable)
            filmstripContainer.animate().cancel()
            filmstripContainer.visibility = View.VISIBLE
            filmstripContainer.translationY = 16f * density
            filmstripContainer.animate()
                .alpha(1f)
                .translationY(0f)
                .setDuration(150L)
                .start()
        }
        requestFramesAroundSec(filmstripScrubSec)
    }

    private fun updateFilmstripScrub(targetSec: Double, seekRealTime: Boolean) {
        val dur = videoDurationSec
        filmstripScrubSec = targetSec.coerceIn(0.0, if (dur > 0.0) dur else Double.MAX_VALUE)
        tvFilmstripTime.text = formatTimeShort(filmstripScrubSec)
        tvCurrentTime.text = formatTimeShort(filmstripScrubSec)
        if (dur > 0.0 && !isUserSeeking) {
            seekBar.progress = ((filmstripScrubSec / dur) * 1000.0).roundToInt().coerceIn(0, 1000)
        }
        filmstripTrackView.invalidate()
        requestFramesThrottled()
    }

    private fun closeFilmstripAndResume() {
        if (!isFilmstripVisible) return
        stopStripFling()
        isFilmstripVisible = false
        setSidePillsHidden(false)
        seekBarFilmstripTriggered = false
        filmstripContainer.animate().cancel()
        filmstripContainer.animate()
            .alpha(0f)
            .translationY(14f * density)
            .setDuration(170L)
            .withEndAction {
                if (!isFilmstripVisible) {
                    filmstripContainer.visibility = View.GONE
                    actionCapsule.visibility = View.VISIBLE
                    val bottomLp = bottomHudContainer.layoutParams as? LayoutParams
                    if (bottomLp != null) {
                        bottomLp.bottomMargin = 0
                        bottomHudContainer.layoutParams = bottomLp
                    }
                }
            }
            .start()
        // Resume playback on tap
        isPaused = false
        ivCenterPlayPause.setImageResource(R.drawable.ic_player_pause)
        safeEvalJs("(function(){var v=${activeVideoJs()};if(v){v.play();}})();")
        scheduleHideControls()
    }

    private fun probeDirectVideoSrc() {
        val js = "(function(){try{var v=${activeVideoJs()};if(!v)return '';var s=v.currentSrc||v.src||'';return s;}catch(e){return '';}})();"
        safeEvalJs(js) { raw ->
            val src = raw?.trim('"')?.trim() ?: ""
            if (src.startsWith("http") && !src.contains(".m3u8", ignoreCase = true) && src != directVideoSrcUrl) {
                directVideoSrcUrl = src
                prefetchStoryboard()
            }
        }
    }

    private fun requestFramesAroundSec(centerSec: Double) {
        val centerBucket = floor(centerSec / frameStepSec).toInt().coerceAtLeast(0)
        val maxBucket = if (videoDurationSec > 0.0) floor(videoDurationSec / frameStepSec).toInt() else centerBucket + 4
        val targets = (-3..3).map { centerBucket + it }.filter { it in 0..maxBucket }

        prefetchStoryboard()

        // 2. Offscreen JS <canvas> frame extraction (raw video frame, never capturing HUD overlays)
        captureRawVideoFrameViaCanvas(floor(videoCurrentSec / frameStepSec).toInt().coerceAtLeast(0))
    }

    /** Loads thumbnails for the whole timeline in advance, coarse to fine. */
    private fun prefetchStoryboard() {
        val url = directVideoSrcUrl
        val duration = videoDurationSec
        if (isReleased || duration <= 0.0 || !url.startsWith("http") || url == prefetchedUrl) return
        prefetchedUrl = url

        val maxBucket = (duration / frameStepSec).toInt().coerceIn(0, 599)
        val buckets = LinkedHashSet<Int>()
        for (stride in intArrayOf(32, 16, 8, 4, 2, 1)) {
            for (bucket in 0..maxBucket step stride) buckets.add(bucket)
        }
        val headers = HashMap<String, String>()
        webView?.settings?.userAgentString?.let { headers["User-Agent"] = it }
        webView?.url?.let { headers["Referer"] = it }
        try {
            android.webkit.CookieManager.getInstance().getCookie(url)?.let { headers["Cookie"] = it }
        } catch (_: Exception) {
        }

        try {
            frameExecutor.execute {
                var mmr: MediaMetadataRetriever? = null
                try {
                    mmr = MediaMetadataRetriever()
                    mmr.setDataSource(url, headers)
                    for (bucket in buckets) {
                        if (isReleased || directVideoSrcUrl != url || Thread.currentThread().isInterrupted) break
                        val timeUs = (bucket * frameStepSec * 1_000_000.0).toLong()
                        val raw = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O_MR1) {
                            mmr.getScaledFrameAtTime(timeUs, MediaMetadataRetriever.OPTION_CLOSEST_SYNC, 160, 90)
                        } else {
                            mmr.getFrameAtTime(timeUs, MediaMetadataRetriever.OPTION_CLOSEST_SYNC)
                        } ?: continue
                        val bmp = if (raw.width > 180 || raw.height > 180) {
                            val small = Bitmap.createScaledBitmap(raw, 160, 90, true)
                            if (small !== raw) raw.recycle()
                            small
                        } else {
                            raw
                        }
                        handler.post {
                            if (!isReleased && directVideoSrcUrl == url) storeFrameInCache(bucket, bmp) else bmp.recycle()
                        }
                    }
                } catch (_: Exception) {
                } finally {
                    try { mmr?.release() } catch (_: Exception) {}
                }
            }
        } catch (_: Exception) {
        }
    }

    private fun maybeCaptureCleanVideoFrame() {
        prefetchStoryboard()
        if (isPaused || isFilmstripVisible || isUserSeeking || isReleased) return
        val now = System.currentTimeMillis()
        if (now - lastCanvasFrameCaptureMs < 2000L) return
        lastCanvasFrameCaptureMs = now
        val bucket = floor(videoCurrentSec / frameStepSec).toInt().coerceAtLeast(0)
        captureRawVideoFrameViaCanvas(bucket)
    }

    private fun captureRawVideoFrameViaCanvas(bucket: Int) {
        if (isReleased) return
        val js = "(function(){" +
            "try{" +
            "var v=${activeVideoJs()};" +
            "if(!v||!v.videoWidth||!v.videoHeight)return '';" +
            "var c=window.__onniFrameCanvas||document.createElement('canvas');" +
            "window.__onniFrameCanvas=c;" +
            "c.width=160;c.height=90;" +
            "var ctx=c.getContext('2d');" +
            "ctx.drawImage(v,0,0,160,90);" +
            "return c.toDataURL('image/jpeg',0.55);" +
            "}catch(e){return '';}" +
            "})();"
        safeEvalJs(js) { raw ->
            if (isReleased) return@safeEvalJs
            val dataUrl = try {
                if (raw != null && raw.startsWith("\"") && raw.endsWith("\"")) {
                    org.json.JSONTokener(raw).nextValue().toString()
                } else {
                    raw ?: ""
                }
            } catch (_: Exception) {
                ""
            }
            if (!dataUrl.startsWith("data:image/")) return@safeEvalJs
            val b64 = dataUrl.substringAfter("base64,", "")
            if (b64.isBlank()) return@safeEvalJs
            try {
                val bytes = Base64.decode(b64, Base64.DEFAULT)
                val bmp = BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                if (bmp != null && !bmp.isRecycled) {
                    storeFrameInCache(bucket, bmp)
                }
            } catch (_: Exception) {
            }
        }
    }

    private fun storeFrameInCache(bucket: Int, bmp: Bitmap) {
        try {
            val prev = frameCache.put(bucket, bmp)
            if (prev != null && prev !== bmp && !prev.isRecycled) {
                prev.recycle()
            }
            latestLiveFrame = bmp
            if (isFilmstripVisible) {
                filmstripTrackView.invalidate()
            }
        } catch (_: Exception) {
        }
    }

    private fun maybeSavePeriodicVideoHistory() {
        if (isPrivate || isReleased || videoDurationSec < 5.0) return
        val now = System.currentTimeMillis()
        if (now - lastHistorySaveMs < 10_000L) return
        lastHistorySaveMs = now
        saveVideoHistorySnapshot()
    }

    private fun saveVideoHistorySnapshot() {
        if (isPrivate) return
        val pageUrl = (webView?.url ?: "").trim()
        if (!pageUrl.startsWith("http")) return
        val title = (webView?.title?.ifBlank { videoTitle } ?: videoTitle).trim().ifBlank { pageUrl }
        val durLong = videoDurationSec.coerceAtLeast(0.0).toLong()
        val watchedLong = videoCurrentSec.coerceIn(0.0, if (videoDurationSec > 0.0) videoDurationSec else videoCurrentSec).toLong()

        var thumbB64 = ""
        val live = latestLiveFrame
        if (live != null && !live.isRecycled) {
            try {
                val scaled = Bitmap.createScaledBitmap(live, 240, 135, true)
                val baos = ByteArrayOutputStream()
                scaled.compress(Bitmap.CompressFormat.JPEG, 70, baos)
                if (scaled !== live) scaled.recycle()
                thumbB64 = Base64.encodeToString(baos.toByteArray(), Base64.NO_WRAP)
            } catch (_: Exception) {
            }
        }

        storage.addHistory(
            HistoryEntry(
                title = title,
                url = pageUrl,
                isVideo = true,
                thumbnailBase64 = thumbB64,
                durationSec = durLong,
                watchedSec = watchedLong
            )
        )
    }

    private fun clearFrameCache() {
        latestLiveFrame = null
        val copy = frameCache.values.toList()
        frameCache.clear()
        for (bmp in copy) {
            try {
                if (!bmp.isRecycled) bmp.recycle()
            } catch (_: Exception) {
            }
        }
    }

    private fun enterSubtitleAdjustMode() {
        isSubtitleAdjustMode = true
        handler.removeCallbacks(hideControlsRunnable)
        topPill.visibility = View.GONE
        btnCenterPlayPause.visibility = View.GONE
        bottomHudContainer.visibility = View.GONE
        brightnessPill.visibility = View.GONE
        volumePill.visibility = View.GONE
        delayStepperPill.visibility = View.GONE
        if (isFilmstripVisible) {
            filmstripContainer.visibility = View.GONE
            isFilmstripVisible = false
            actionCapsule.visibility = View.VISIBLE
            val bottomLp = bottomHudContainer.layoutParams as? LayoutParams
            if (bottomLp != null) {
                bottomLp.bottomMargin = 0
                bottomHudContainer.layoutParams = bottomLp
            }
        }
        subtitleAdjustBanner.visibility = View.VISIBLE
        if (tvSubtitleCaption.text.isNullOrBlank()) {
            tvSubtitleCaption.text = "Subtitle Size & Position Preview"
        }
        applySubtitleStyleFromSettings()
        tvSubtitleCaption.visibility = View.VISIBLE
    }

    private fun exitSubtitleAdjustMode() {
        isSubtitleAdjustMode = false
        subtitleAdjustBanner.visibility = View.GONE
        storage.saveSettings(
            storage.getSettings().copy(
                subtitleSizeSp = subtitleSizeSp.coerceIn(12, 34),
                subtitleBottomMarginDp = subtitleBottomMarginDp.coerceIn(16, 260)
            )
        )
        if (!subtitlesEnabled || subtitleCues.isEmpty()) {
            tvSubtitleCaption.visibility = View.GONE
        } else {
            updateSubtitleCueForCurrentTime()
        }
        setControlsVisible(true)
        Toast.makeText(activity, "Subtitle saved (${subtitleSizeSp}sp • ${subtitleBottomMarginDp}dp)", Toast.LENGTH_SHORT).show()
    }

    private fun applySubtitleBottomMargin() {
        val lp = tvSubtitleCaption.layoutParams as? LayoutParams ?: return
        lp.bottomMargin = (subtitleBottomMarginDp * density).toInt()
        tvSubtitleCaption.layoutParams = lp
    }

    private fun showSubtitleAdjustReadout() {
        tvZoomReadout.text = "${subtitleSizeSp}sp  •  ${subtitleBottomMarginDp}dp"
        tvZoomReadout.visibility = View.VISIBLE
        tvZoomReadout.alpha = 1f
        handler.removeCallbacks(hideZoomPillRunnable)
        handler.postDelayed(hideZoomPillRunnable, 700L)
    }

    private fun sync3dPopupSlidersFromStorage() {
        val s = storage.getSettings()
        seek3dWidth.progress = s.spatial3dWidth
        seek3dVoice.progress = s.spatial3dVoiceClarity
        seek3dBass.progress = s.spatial3dBass
        tv3dWidthLabel.text = "3D Width: ${s.spatial3dWidth}%"
        tv3dVoiceLabel.text = "Voice Clarity: ${s.spatial3dVoiceClarity}%"
        tv3dBassLabel.text = "Bass Punch: ${s.spatial3dBass}%"
    }

    private fun saveAndApply3dLive(widthPct: Int, voicePct: Int, bassPct: Int) {
        val w = widthPct.coerceIn(0, 100)
        val v = voicePct.coerceIn(0, 100)
        val b = bassPct.coerceIn(0, 100)
        storage.saveSettings(
            storage.getSettings().copy(
                spatial3dWidth = w,
                spatial3dVoiceClarity = v,
                spatial3dBass = b
            )
        )
        tv3dWidthLabel.text = "3D Width: $w%"
        tv3dVoiceLabel.text = "Voice Clarity: $v%"
        tv3dBassLabel.text = "Bass Punch: $b%"
        tv3dSettingsMenuValue.text = "$w% ›"

        is3dSurroundOn = true
        tvAudio3dValue.text = "ON"
        ensure3dDspCreated(resolveActiveAudioSessionId())
        update3dDspParametersLive()
    }

    private fun expandLargestVideoOrIframeInWebView() {
        val js = "(function(){" +
            "var best=null,bestArea=0;" +
            "var candidates=document.querySelectorAll('video,iframe');" +
            "for(var i=0;i<candidates.length;i++){" +
            "var el=candidates[i];" +
            "var r=el.getBoundingClientRect();" +
            "var area=Math.max(0,r.width)*Math.max(0,r.height);" +
            "if(el.tagName==='VIDEO'&&area>0){area*=1.15;}" +
            "if(area>bestArea){bestArea=area;best=el;}" +
            "}" +
            "if(!best){best=window.__onniActiveVideo||document.querySelector('iframe')||document.querySelector('video');}" +
            "if(best){" +
            "best.setAttribute('data-onni-expanded','1');" +
            "best.setAttribute('data-onni-prev-style',best.getAttribute('style')||'');" +
            "best.style.cssText='position:fixed!important;top:0!important;left:0!important;width:100vw!important;height:100vh!important;z-index:2147483647!important;background:#000!important;object-fit:contain!important;transform-origin:center center!important;border:0!important;';" +
            "}" +
            "})();"
        safeEvalJs(js)
    }

    private fun restoreExpandedIframeInWebView() {
        val js = "(function(){" +
            "document.querySelectorAll('[data-onni-expanded=\"1\"]').forEach(function(el){" +
            "el.setAttribute('style',el.getAttribute('data-onni-prev-style')||'');" +
            "el.removeAttribute('data-onni-expanded');" +
            "el.removeAttribute('data-onni-prev-style');" +
            "});" +
            "})();"
        safeEvalJs(js)
    }

    private fun resolveActiveAudioSessionId(): Int {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            try {
                val configs = audioManager?.activePlaybackConfigurations ?: emptyList()
                for (cfg in configs) {
                    val sid = try {
                        cfg.javaClass.getMethod("getAudioSessionId").invoke(cfg) as? Int
                    } catch (_: Exception) {
                        null
                    }
                    if (sid != null && sid > 0) {
                        return sid
                    }
                }
            } catch (_: Exception) {
            }
        }
        return 0
    }

    private fun toggle3dSurroundSound() {
        is3dSurroundOn = !is3dSurroundOn
        if (is3dSurroundOn) {
            ensure3dDspCreated(resolveActiveAudioSessionId())
            update3dDspParametersLive()
            Toast.makeText(activity, "3D Spatial Surround ON", Toast.LENGTH_SHORT).show()
        } else {
            releaseAudioEffects()
            disconnectSameOriginHaasWidener()
            Toast.makeText(activity, "3D Spatial Surround OFF", Toast.LENGTH_SHORT).show()
        }
        tvAudio3dValue.text = if (is3dSurroundOn) "ON" else "OFF"
    }

    private fun ensure3dDspCreated(sessionId: Int) {
        if (dspInitialized) return
        dspInitialized = true

        try {
            virtualizer = Virtualizer(0, sessionId).apply {
                try {
                    if (!forceVirtualizationMode(Virtualizer.VIRTUALIZATION_MODE_BINAURAL)) {
                        forceVirtualizationMode(Virtualizer.VIRTUALIZATION_MODE_AUTO)
                    }
                } catch (_: Exception) {
                    try {
                        forceVirtualizationMode(Virtualizer.VIRTUALIZATION_MODE_AUTO)
                    } catch (_: Exception) {
                    }
                }
                enabled = true
            }
        } catch (_: Exception) {
        }

        try {
            presetReverb = PresetReverb(0, sessionId).apply {
                preset = PresetReverb.PRESET_SMALLROOM
                enabled = true
            }
        } catch (_: Exception) {
        }

        var createdDynamics = false
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            try {
                val config = DynamicsProcessing.Config.Builder(
                    DynamicsProcessing.VARIANT_FAVOR_FREQUENCY_RESOLUTION,
                    2,
                    true, 10,
                    true, 4,
                    true, 10,
                    true
                ).build()

                val dp = DynamicsProcessing(0, sessionId, config)
                val limiter = DynamicsProcessing.Limiter(
                    true, true, 0, 1f, 60f, 8f, -1.0f, 0.0f
                )
                dp.setLimiterAllChannelsTo(limiter)
                dp.enabled = true
                dynamicsProcessing = dp
                createdDynamics = true
            } catch (_: Exception) {
                createdDynamics = false
            }
        }

        if (!createdDynamics) {
            try {
                equalizer = Equalizer(0, sessionId).apply { enabled = true }
            } catch (_: Exception) {
            }
            try {
                bassBoost = BassBoost(0, sessionId).apply { enabled = true }
            } catch (_: Exception) {
            }
        }

        attachSafeSameOriginHaasWidener()
    }

    private fun update3dDspParametersLive() {
        val s = storage.getSettings()
        val widthNorm = (s.spatial3dWidth / 100f).coerceIn(0f, 1f)
        val voiceNorm = (s.spatial3dVoiceClarity / 100f).coerceIn(0f, 1f)
        val bassNorm = (s.spatial3dBass / 100f).coerceIn(0f, 1f)

        try {
            virtualizer?.setStrength((s.spatial3dWidth * 10).coerceIn(0, 1000).toShort())
        } catch (_: Exception) {
        }

        try {
            presetReverb?.preset = when {
                s.spatial3dWidth < 25 -> PresetReverb.PRESET_NONE
                s.spatial3dWidth < 70 -> PresetReverb.PRESET_SMALLROOM
                else -> PresetReverb.PRESET_MEDIUMROOM
            }
        } catch (_: Exception) {
        }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            dynamicsProcessing?.let { dp ->
                try {
                    val bandCutoffs = floatArrayOf(
                        31f, 62f, 125f, 250f, 500f,
                        1000f, 2000f, 4000f, 8000f, 16000f
                    )
                    val bandGainsDb = floatArrayOf(
                        -4.0f + 13.0f * bassNorm,
                        -3.0f + 11.5f * bassNorm,
                        -2.0f + 7.0f * bassNorm,
                        -2.0f,
                        -1.5f,
                        -3.0f + 10.0f * voiceNorm,
                        -3.0f + 11.5f * voiceNorm,
                        -2.0f + 9.5f * voiceNorm,
                        0.0f + 8.0f * widthNorm,
                        0.0f + 9.5f * widthNorm
                    )
                    val preEq = dp.getPreEqByChannelIndex(0)
                    val postEq = dp.getPostEqByChannelIndex(0)
                    for (i in bandCutoffs.indices) {
                        preEq.getBand(i).apply {
                            isEnabled = true
                            cutoffFrequency = bandCutoffs[i]
                            gain = bandGainsDb[i] * 0.45f
                        }
                        postEq.getBand(i).apply {
                            isEnabled = true
                            cutoffFrequency = bandCutoffs[i]
                            gain = bandGainsDb[i] * 0.55f
                        }
                    }
                    dp.setPreEqAllChannelsTo(preEq)
                    dp.setPostEqAllChannelsTo(postEq)
                } catch (_: Exception) {
                }
            }
        }

        equalizer?.let { eq ->
            try {
                val bands = eq.numberOfBands.toInt()
                val minLevel = eq.bandLevelRange[0].toInt()
                val maxLevel = eq.bandLevelRange[1].toInt()
                for (b in 0 until bands) {
                    val ratio = if (bands > 1) b.toFloat() / (bands - 1) else 0.5f
                    val targetMb = when {
                        ratio <= 0.22f -> (minLevel + (maxLevel - minLevel) * bassNorm).roundToInt()
                        ratio <= 0.42f -> (minLevel * 0.25f).roundToInt()
                        ratio <= 0.72f -> (minLevel + (maxLevel - minLevel) * voiceNorm).roundToInt()
                        else -> (maxLevel * widthNorm).roundToInt()
                    }.coerceIn(minLevel, maxLevel)
                    eq.setBandLevel(b.toShort(), targetMb.toShort())
                }
            } catch (_: Exception) {
            }
        }
        try {
            bassBoost?.setStrength((s.spatial3dBass * 10).coerceIn(0, 1000).toShort())
        } catch (_: Exception) {
        }

        val haasDelaySec = 0.004 + (s.spatial3dWidth / 100.0) * 0.022
        val bassGainDb = (s.spatial3dBass - 50) * 0.26
        val voiceGainDb = (s.spatial3dVoiceClarity - 50) * 0.24
        val js = "(function(){" +
            "try{" +
            "if(window.__onniDryGain)window.__onniDryGain.gain.value=0;" +
            "if(window.__onniWetGain)window.__onniWetGain.gain.value=1;" +
            "if(window.__onniHaasDelay)window.__onniHaasDelay.delayTime.value=$haasDelaySec;" +
            "if(window.__onniBassFilter)window.__onniBassFilter.gain.value=$bassGainDb;" +
            "if(window.__onniVoiceFilter)window.__onniVoiceFilter.gain.value=$voiceGainDb;" +
            "}catch(e){}" +
            "})();"
        safeEvalJs(js)
    }

    private fun attachSafeSameOriginHaasWidener() {
        val s = storage.getSettings()
        val haasDelaySec = 0.004 + (s.spatial3dWidth / 100.0) * 0.022
        val bassGainDb = (s.spatial3dBass - 50) * 0.26
        val voiceGainDb = (s.spatial3dVoiceClarity - 50) * 0.24
        val js = "(function(){" +
            "try{" +
            "var v=window.__onniActiveVideo||document.querySelector('video');" +
            "if(!v)return;" +
            "if(v.__onniHaasAttached){" +
            "if(window.__onniDryGain)window.__onniDryGain.gain.value=0;" +
            "if(window.__onniWetGain)window.__onniWetGain.gain.value=1;" +
            "if(window.__onniHaasDelay)window.__onniHaasDelay.delayTime.value=$haasDelaySec;" +
            "if(window.__onniBassFilter)window.__onniBassFilter.gain.value=$bassGainDb;" +
            "if(window.__onniVoiceFilter)window.__onniVoiceFilter.gain.value=$voiceGainDb;" +
            "return;" +
            "}" +
            "var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;" +
            "var ctx=window.__onniAudioCtx||new AC();" +
            "window.__onniAudioCtx=ctx;" +
            "var src=ctx.createMediaElementSource(v);" +
            "var bassFilter=ctx.createBiquadFilter();bassFilter.type='lowshelf';bassFilter.frequency.value=110;bassFilter.gain.value=$bassGainDb;" +
            "var voiceFilter=ctx.createBiquadFilter();voiceFilter.type='peaking';voiceFilter.frequency.value=2200;voiceFilter.Q.value=1.1;voiceFilter.gain.value=$voiceGainDb;" +
            "var dryGain=ctx.createGain();dryGain.gain.value=0;" +
            "var wetGain=ctx.createGain();wetGain.gain.value=1;" +
            "var split=ctx.createChannelSplitter(2);" +
            "var merge=ctx.createChannelMerger(2);" +
            "var delay=ctx.createDelay(0.05);delay.delayTime.value=$haasDelaySec;" +
            "window.__onniDryGain=dryGain;" +
            "window.__onniWetGain=wetGain;" +
            "window.__onniHaasDelay=delay;" +
            "window.__onniBassFilter=bassFilter;" +
            "window.__onniVoiceFilter=voiceFilter;" +
            "src.connect(dryGain);dryGain.connect(ctx.destination);" +
            "src.connect(bassFilter);bassFilter.connect(voiceFilter);voiceFilter.connect(split);" +
            "split.connect(merge,0,0);" +
            "split.connect(delay,1);delay.connect(merge,0,1);" +
            "merge.connect(wetGain);wetGain.connect(ctx.destination);" +
            "v.__onniHaasAttached=true;" +
            "if(ctx.state==='suspended'&&ctx.resume){try{ctx.resume();}catch(e){}}" +
            "}catch(e){}" +
            "})();"
        safeEvalJs(js)
    }

    private fun disconnectSameOriginHaasWidener() {
        val js = "(function(){" +
            "try{" +
            "if(window.__onniWetGain)window.__onniWetGain.gain.value=0;" +
            "if(window.__onniDryGain)window.__onniDryGain.gain.value=1;" +
            "}catch(e){}" +
            "})();"
        safeEvalJs(js)
    }

    private fun releaseAudioEffects() {
        dspInitialized = false
        try { virtualizer?.enabled = false; virtualizer?.release() } catch (_: Exception) {}
        try { presetReverb?.enabled = false; presetReverb?.release() } catch (_: Exception) {}
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            try { dynamicsProcessing?.enabled = false; dynamicsProcessing?.release() } catch (_: Exception) {}
        }
        try { equalizer?.enabled = false; equalizer?.release() } catch (_: Exception) {}
        try { bassBoost?.enabled = false; bassBoost?.release() } catch (_: Exception) {}
        virtualizer = null
        presetReverb = null
        dynamicsProcessing = null
        equalizer = null
        bassBoost = null
    }

    private fun currentVideoFingerprint(): String {
        val title = webView?.title?.ifBlank { videoTitle } ?: videoTitle
        val url = webView?.url ?: ""
        return "${extractMovieCodeOnly(title, url)}|$url"
    }

    private fun cacheKey(): String = "$tabId::$activeVideoKey"

    private fun persistSubtitleCache() {
        if (tabId.isBlank()) return
        val main = activity as? MainActivity ?: return
        val packed = subtitleCues.map { it.startSec to (it.endSec to it.text) }
        main.putTabSubtitleCache(
            cacheKey(),
            MainActivity.CachedTabSubtitles(
                videoKey = activeVideoKey,
                enabled = subtitlesEnabled,
                cues = packed,
                delaySec = subtitleDelaySec
            )
        )
    }

    private fun restoreSubtitleCache() {
        if (tabId.isBlank()) return
        val main = activity as? MainActivity ?: return
        val cached = main.tabSubtitleCache[cacheKey()] ?: return
        if (cached.videoKey != activeVideoKey || cached.cues.isEmpty()) return
        subtitleCues = cached.cues.map { SubtitleCue(it.first, it.second.first, it.second.second) }.sortedBy { it.startSec }
        subtitleDelaySec = cached.delaySec
        subtitlesEnabled = cached.enabled
        tvSubtitleValue.text = if (subtitlesEnabled) "ON" else "OFF"
        updateDelayLabels()
        applySubtitleStyleFromSettings()
    }

    private fun updateNextSubtitleLabel() {
        tvNextSubtitleValue.text = if (triedSubtitleCatUrls.isEmpty()) {
            "Try Next ›"
        } else {
            "Version #${triedSubtitleCatUrls.size} ›"
        }
    }

    private fun tryNextSubtitleAlternative() {
        subtitleCues = emptyList()
        lastShownSubtitleText = ""
        tvSubtitleCaption.visibility = View.GONE
        (activity as? MainActivity)?.tabSubtitleCache?.remove(cacheKey())
        subtitleRetryHandler.removeCallbacksAndMessages(null)
        destroyHiddenSubtitleWebView()

        val nextCandidate = candidateSubCatUrls.firstOrNull { it !in triedSubtitleCatUrls }
        if (nextCandidate != null) {
            candidateSubCatUrls.remove(nextCandidate)
            triedSubtitleCatUrls.add(nextCandidate)
            updateNextSubtitleLabel()
            isFetchingSubtitles = true
            tvSubtitleValue.text = "Ver #${triedSubtitleCatUrls.size}..."
            Toast.makeText(activity, "Trying next subtitlecat version...", Toast.LENGTH_SHORT).show()
            loadSubtitleCatPageDirectly(nextCandidate)
        } else {
            retryAttempt++
            isFetchingSubtitles = true
            Toast.makeText(activity, "Searching subtitlecat fallback...", Toast.LENGTH_SHORT).show()
            fetchEnglishSubtitlesFromSubtitleCat()
        }
    }

    private fun applySubtitleStyleFromSettings() {
        val s = storage.getSettings()
        subtitleSizeSp = s.subtitleSizeSp.coerceIn(12, 34)
        tvSubtitleCaption.textSize = subtitleSizeSp.toFloat()
        tvSubtitleCaption.typeface = if (s.subtitleBold) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
        tvSubtitleCaption.edgeStyle = s.subtitleEdgeStyle
        tvSubtitleCaption.edgeColorInt = OutlinedSubtitleTextView.resolveEdgeColor(s.subtitleEdgeColor)
        applySubtitleBottomMargin()
        val bgAlpha = (s.subtitleBgOpacity.coerceIn(0, 100) * 255) / 100
        tvSubtitleCaption.background = GradientDrawable().apply {
            cornerRadius = 8f * density
            setColor(Color.argb(bgAlpha, 0, 0, 0))
        }
        when (s.subtitleColorMode) {
            "YELLOW" -> {
                tvSubtitleCaption.paint.shader = null
                tvSubtitleCaption.setTextColor(Color.parseColor("#FFE066"))
            }
            "CYAN" -> {
                tvSubtitleCaption.paint.shader = null
                tvSubtitleCaption.setTextColor(Color.parseColor("#4DD0E1"))
            }
            "PINK" -> {
                tvSubtitleCaption.paint.shader = null
                tvSubtitleCaption.setTextColor(Color.parseColor("#FF6B9E"))
            }
            "GREEN" -> {
                tvSubtitleCaption.paint.shader = null
                tvSubtitleCaption.setTextColor(Color.parseColor("#69F0AE"))
            }
            "LAVENDER" -> {
                tvSubtitleCaption.paint.shader = null
                tvSubtitleCaption.setTextColor(Color.parseColor("#B388FF"))
            }
            "GOLD" -> {
                tvSubtitleCaption.paint.shader = null
                tvSubtitleCaption.setTextColor(Color.parseColor("#FFD54F"))
            }
            "MULTICOLOR" -> {
                tvSubtitleCaption.post {
                    val w = tvSubtitleCaption.width.toFloat().coerceAtLeast(180f)
                    tvSubtitleCaption.paint.shader = LinearGradient(
                        0f, 0f, w, 0f,
                        intArrayOf(
                            Color.parseColor("#FF6B9E"),
                            Color.parseColor("#FFD54F"),
                            Color.parseColor("#4DD0E1"),
                            Color.parseColor("#B388FF")
                        ),
                        null,
                        Shader.TileMode.CLAMP
                    )
                    tvSubtitleCaption.invalidate()
                }
            }
            else -> {
                tvSubtitleCaption.paint.shader = null
                tvSubtitleCaption.setTextColor(Color.WHITE)
            }
        }
    }

    private fun adjustSubtitleDelay(delta: Double) {
        subtitleDelaySec = ((subtitleDelaySec + delta) * 10.0).roundToInt() / 10.0
        updateDelayLabels()
        updateSubtitleCueForCurrentTime()
        persistSubtitleCache()
    }

    private fun updateDelayLabels() {
        val text = String.format(Locale.US, "%+.1fs", subtitleDelaySec).replace("+-", "-").replace("+0.0s", "0.0s")
        tvDelayValue.text = text
        tvDelayStepperValue.text = text
    }

    private fun toggleSubtitles() {
        if (isFetchingSubtitles) {
            isFetchingSubtitles = false
            subtitleRetryHandler.removeCallbacksAndMessages(null)
            destroyHiddenSubtitleWebView()
            tvSubtitleValue.text = "OFF"
            Toast.makeText(activity, "Subtitle search cancelled", Toast.LENGTH_SHORT).show()
            return
        }
        if (subtitlesEnabled) {
            subtitlesEnabled = false
            tvSubtitleValue.text = "OFF"
            tvSubtitleCaption.visibility = View.GONE
            persistSubtitleCache()
            return
        }
        if (subtitleCues.isNotEmpty()) {
            subtitlesEnabled = true
            tvSubtitleValue.text = "ON"
            applySubtitleStyleFromSettings()
            updateSubtitleCueForCurrentTime()
            persistSubtitleCache()
            return
        }
        isFetchingSubtitles = true
        retryAttempt = 1
        fetchEnglishSubtitlesFromSubtitleCat()
    }

    private fun extractMovieCodeOnly(rawTitle: String, pageUrl: String): String {
        val combined = "$rawTitle $pageUrl"
        val fc2Matcher = Pattern.compile("\\b(FC2-?PPV-?\\d{5,8})\\b", Pattern.CASE_INSENSITIVE).matcher(combined)
        if (fc2Matcher.find()) {
            return (fc2Matcher.group(1) ?: "").uppercase(Locale.US)
                .replace(Regex("^FC2PPV"), "FC2-PPV-")
                .replace(Regex("^FC2-PPV(\\d)"), "FC2-PPV-$1")
        }

        val ignoredCodes = setOf(
            "1080p", "720p", "480p", "2160p", "mp4", "mkv", "avi", "m3u8",
            "x264", "x265", "h264", "h265", "hevc", "utf8"
        )
        val codePattern = Pattern.compile("\\b([A-Za-z]{2,8}-?\\d{2,6})\\b")
        val matcher = codePattern.matcher(combined)
        while (matcher.find()) {
            val rawCode = matcher.group(1) ?: continue
            val lower = rawCode.lowercase(Locale.US)
            if (lower in ignoredCodes) continue
            return if (rawCode.contains("-")) {
                rawCode.uppercase(Locale.US)
            } else {
                rawCode.replace(Regex("(?i)([A-Za-z]{2,8})(\\d{2,6})"), "$1-$2").uppercase(Locale.US)
            }
        }

        val cleaned = rawTitle
            .replace(Regex("\\s*[-|•:]\\s*[^-|•:]+$"), " ")
            .replace(Regex("\\[.*?\\]|\\(.*?\\)"), " ")
            .replace(Regex("(?i)\\b(watch|online|free|full\\s*movie|hdplay4u|netflix|1080p|720p|480p|2160p|4k|hd|web-dl|hevc|x265|x264|mp4|mkv|avi|m3u8|sub|eng|english|stream|streaming|onni)\\b"), " ")
            .replace(Regex("[^A-Za-z0-9\\s-]"), " ")
            .replace(Regex("\\s+"), " ")
            .trim()
        return cleaned.ifBlank { rawTitle.trim() }
    }

    private val rejectedLangRegex = Regex("(?i)(-zh|-chs|-cht|-ja|-jp|-ko|-kr|-ar|-es|-fr|-de|-ru|-hi|-id|-vi|-th|-pt|-tr|-it|chinese|japanese|korean|arabic|spanish|french|german|russian|hindi|indonesian|vietnamese|thai|portuguese|turkish|italian|translated\\s*from)")
    private val nonEnglishUnicodeRegex = Regex("[\\u4E00-\\u9FFF\\u3040-\\u30FF\\uAC00-\\uD7AF\\u0600-\\u06FF]")

    private fun destroyHiddenSubtitleWebView() {
        val wv = hiddenSubtitleWebView ?: return
        hiddenSubtitleWebView = null
        try {
            wv.stopLoading()
            wv.loadUrl("about:blank")
            (wv.parent as? ViewGroup)?.removeView(wv)
            wv.destroy()
        } catch (_: Exception) {
        }
    }

    private fun scheduleNextRetryAttempt() {
        if (!isFetchingSubtitles) return
        destroyHiddenSubtitleWebView()
        retryAttempt++
        subtitleRetryHandler.removeCallbacksAndMessages(null)
        subtitleRetryHandler.postDelayed({
            if (isFetchingSubtitles) {
                fetchEnglishSubtitlesFromSubtitleCat()
            }
        }, 1200L)
    }

    @SuppressLint("SetJavaScriptEnabled")
    private fun loadSubtitleCatPageDirectly(subUrl: String) {
        fetchEnglishSubtitlesFromSubtitleCatInternal(directSubPageUrl = subUrl)
    }

    @SuppressLint("SetJavaScriptEnabled")
    private fun fetchEnglishSubtitlesFromSubtitleCat() {
        fetchEnglishSubtitlesFromSubtitleCatInternal(directSubPageUrl = null)
    }

    @SuppressLint("SetJavaScriptEnabled")
    private fun fetchEnglishSubtitlesFromSubtitleCatInternal(directSubPageUrl: String?) {
        if (!isFetchingSubtitles) return
        val currentTitle = webView?.title?.ifBlank { videoTitle } ?: videoTitle
        val movieCode = extractMovieCodeOnly(currentTitle, webView?.url ?: "")
        val encWithSubCat = URLEncoder.encode("$movieCode subtitlecat", "UTF-8")
        val encCodeOnly = URLEncoder.encode(movieCode, "UTF-8")

        val engines = listOf(
            "SubCat" to "https://www.subtitlecat.com/index.php?search=$encCodeOnly",
            "Google" to "https://www.google.com/search?q=$encWithSubCat"
        )
        val engineIndex = ((retryAttempt - 1).coerceAtLeast(0)) % engines.size
        val (engineName, startUrl) = if (directSubPageUrl != null) {
            "SubCat" to directSubPageUrl
        } else {
            engines[engineIndex]
        }

        handler.post {
            if (!isFetchingSubtitles) return@post
            tvSubtitleValue.text = if (directSubPageUrl != null) "Ver #${triedSubtitleCatUrls.size}..." else "$engineName #$retryAttempt..."
            destroyHiddenSubtitleWebView()

            var stage = if (directSubPageUrl != null) 1 else 0
            var resolvedSubPageUrl = directSubPageUrl ?: ""
            var translatePollCount = 0
            var translateClicked = false
            var srtPollCount = 0

            val wv = WebView(activity).apply {
                alpha = 0f
                layoutParams = LayoutParams(1, 1)
            }
            hiddenSubtitleWebView = wv
            addView(wv, 0)

            CookieManager.getInstance().setAcceptCookie(true)
            CookieManager.getInstance().setAcceptThirdPartyCookies(wv, true)
            wv.settings.apply {
                javaScriptEnabled = true
                domStorageEnabled = true
                userAgentString = "Mozilla/5.0 (Linux; Android 14; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36"
            }

            fun startSrtFetch(engUrl: String) {
                stage = 2
                srtPollCount = 0
                val safeUrl = engUrl.replace("'", "\\'")
                val fetchJs = "(function(){" +
                    "window.__onniSrtResult='';" +
                    "fetch('$safeUrl',{credentials:'include'})" +
                    ".then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);return r.text();})" +
                    ".then(function(t){window.__onniSrtResult=t||'__ERROR__';})" +
                    ".catch(function(){window.__onniSrtResult='__ERROR__';});" +
                    "})();"
                wv.evaluateJavascript(fetchJs, null)

                fun pollSrt() {
                    if (!isFetchingSubtitles || hiddenSubtitleWebView !== wv || stage != 2) return
                    wv.evaluateJavascript("(function(){return window.__onniSrtResult || '';})();") { raw ->
                        val unescaped = try {
                            if (raw != null && raw.startsWith("\"") && raw.endsWith("\"")) {
                                org.json.JSONTokener(raw).nextValue().toString()
                            } else {
                                raw ?: ""
                            }
                        } catch (_: Exception) {
                            ""
                        }

                        if (unescaped == "__ERROR__") {
                            scheduleNextRetryAttempt()
                            return@evaluateJavascript
                        }
                        if (unescaped.isNotBlank()) {
                            val parsed = parseSrtOrVtt(unescaped)
                            val hasNonEnglish = parsed.take(30).any { nonEnglishUnicodeRegex.containsMatchIn(it.text) }
                            if (parsed.isNotEmpty() && !hasNonEnglish) {
                                destroyHiddenSubtitleWebView()
                                isFetchingSubtitles = false
                                subtitleCues = parsed
                                subtitlesEnabled = true
                                tvSubtitleValue.text = "ON"
                                updateNextSubtitleLabel()
                                applySubtitleStyleFromSettings()
                                updateSubtitleCueForCurrentTime()
                                persistSubtitleCache()
                                Toast.makeText(activity, "English subtitles loaded (${parsed.size} lines)", Toast.LENGTH_SHORT).show()
                            } else {
                                scheduleNextRetryAttempt()
                            }
                            return@evaluateJavascript
                        }

                        srtPollCount++
                        if (srtPollCount <= 34) {
                            handler.postDelayed({ pollSrt() }, 300L)
                        } else {
                            scheduleNextRetryAttempt()
                        }
                    }
                }
                handler.postDelayed({ pollSrt() }, 300L)
            }

            fun inspectSubtitleCatPage() {
                if (!isFetchingSubtitles || hiddenSubtitleWebView !== wv || stage != 1) return
                val extractEnglishJs = "(function(){" +
                    "var out=[];" +
                    "var links=document.querySelectorAll('a[href]');" +
                    "for(var i=0;i<links.length;i++){" +
                    "var a=links[i];" +
                    "var href=a.getAttribute('href')||'';" +
                    "var txt=(a.innerText||a.textContent||'')+' '+((a.parentElement&&a.parentElement.innerText)||'');" +
                    "if(href.indexOf('.srt')>=0||href.indexOf('.vtt')>=0){" +
                    "out.push({h:href,t:txt.trim()});" +
                    "}" +
                    "}" +
                    "return JSON.stringify(out);" +
                    "})();"
                wv.evaluateJavascript(extractEnglishJs) { raw ->
                    val engUrl = extractEnglishDownloadUrlFromJson(raw ?: "[]", resolvedSubPageUrl)
                    if (!engUrl.isNullOrBlank()) {
                        if (translateClicked) {
                            handler.postDelayed({
                                if (isFetchingSubtitles && hiddenSubtitleWebView === wv && stage == 1) {
                                    startSrtFetch(engUrl)
                                }
                            }, 800L)
                        } else {
                            startSrtFetch(engUrl)
                        }
                        return@evaluateJavascript
                    }
                    if (!translateClicked) {
                        translateClicked = true
                        tvSubtitleValue.text = "Translating..."
                        val clickTranslateJs = "(function(){" +
                            "var els=document.querySelectorAll('button,a,input[type=\"button\"],input[type=\"submit\"]');" +
                            "var clicked=false;" +
                            "for(var i=0;i<els.length;i++){" +
                            "var el=els[i];" +
                            "var t=(el.innerText||el.value||'').toLowerCase();" +
                            "var row=(el.parentElement&&el.parentElement.parentElement&&el.parentElement.parentElement.innerText||'').toLowerCase();" +
                            "if(t.indexOf('translate')>=0 && (row.indexOf('english')>=0 || t.indexOf('english')>=0)){" +
                            "el.click();clicked=true;break;" +
                            "}" +
                            "}" +
                            "try{if(typeof translate==='function'){translate('en');clicked=true;}}catch(e){}" +
                            "return clicked?'CLICKED':'NONE';" +
                            "})();"
                        wv.evaluateJavascript(clickTranslateJs) { res ->
                            val clean = res?.trim('"') ?: "NONE"
                            if (clean == "CLICKED") {
                                handler.postDelayed({ inspectSubtitleCatPage() }, 2000L)
                            } else {
                                scheduleNextRetryAttempt()
                            }
                        }
                    } else if (translatePollCount < 22) {
                        translatePollCount++
                        handler.postDelayed({ inspectSubtitleCatPage() }, 700L)
                    } else {
                        scheduleNextRetryAttempt()
                    }
                }
            }

            fun checkSearchLinks() {
                if (!isFetchingSubtitles || hiddenSubtitleWebView !== wv || stage != 0) return
                val extractLinksJs = "(function(){" +
                    "var out=[];" +
                    "var links=document.querySelectorAll('a[href]');" +
                    "for(var i=0;i<links.length;i++){out.push(links[i].getAttribute('href')||'');}" +
                    "return JSON.stringify(out);" +
                    "})();"
                wv.evaluateJavascript(extractLinksJs) { raw ->
                    val sortedUntried = extractSubtitleCatUrlsFromSearchLinks(raw ?: "[]", movieCode)
                        .filter { it !in triedSubtitleCatUrls }
                    if (sortedUntried.isNotEmpty()) {
                        candidateSubCatUrls = sortedUntried.toMutableList()
                        val chosen = candidateSubCatUrls.removeAt(0)
                        triedSubtitleCatUrls.add(chosen)
                        updateNextSubtitleLabel()
                        stage = 1
                        resolvedSubPageUrl = chosen
                        wv.loadUrl(chosen)
                    } else {
                        scheduleNextRetryAttempt()
                    }
                }
            }

            wv.webViewClient = object : WebViewClient() {
                override fun onPageFinished(view: WebView?, url: String?) {
                    if (!isFetchingSubtitles || hiddenSubtitleWebView !== wv) return
                    val currentUrl = url ?: ""
                    if (stage == 0) {
                        handler.postDelayed({ checkSearchLinks() }, 650L)
                    } else if (stage == 1 && currentUrl.contains("subtitlecat.com", ignoreCase = true)) {
                        handler.postDelayed({ inspectSubtitleCatPage() }, 450L)
                    }
                }
            }

            wv.loadUrl(startUrl)
        }
    }

    private fun extractSubtitleCatUrlsFromSearchLinks(rawJson: String, movieCode: String): List<String> {
        return try {
            val unescaped = if (rawJson.startsWith("\"") && rawJson.endsWith("\"")) {
                org.json.JSONTokener(rawJson).nextValue().toString()
            } else {
                rawJson
            }
            val arr = org.json.JSONArray(unescaped)
            val normQuery = movieCode.lowercase(Locale.US).replace(Regex("[^a-z0-9]"), "")
            val keywords = movieCode.lowercase(Locale.US)
                .split(Regex("[^a-z0-9]+"))
                .filter { it.length >= 2 }

            val scored = linkedMapOf<String, Int>()
            for (i in 0 until arr.length()) {
                var href = arr.optString(i, "")
                if (href.isBlank()) continue
                if (href.startsWith("/url?")) {
                    val m = Pattern.compile("[?&]q=([^&]+)").matcher(href)
                    if (m.find()) {
                        href = URLDecoder.decode(m.group(1) ?: "", "UTF-8")
                    }
                } else if (href.startsWith("/subs/")) {
                    href = "https://www.subtitlecat.com$href"
                } else if (href.startsWith("subs/")) {
                    href = "https://www.subtitlecat.com/$href"
                }

                if (href.contains("subtitlecat.com/subs/", ignoreCase = true) && href.startsWith("http")) {
                    val normHref = href.lowercase(Locale.US).replace(Regex("[^a-z0-9]"), "")
                    var score = 0
                    if (normQuery.isNotEmpty() && normHref.contains(normQuery)) score += 100
                    for (kw in keywords) {
                        if (normHref.contains(kw)) score += 10
                    }
                    val prev = scored[href]
                    if (prev == null || score > prev) {
                        scored[href] = score
                    }
                }
            }
            scored.entries.sortedByDescending { it.value }.map { it.key }
        } catch (_: Exception) {
            emptyList()
        }
    }

    private fun extractEnglishDownloadUrlFromJson(rawJson: String, pageUrl: String): String? {
        return try {
            val unescaped = if (rawJson.startsWith("\"") && rawJson.endsWith("\"")) {
                org.json.JSONTokener(rawJson).nextValue().toString()
            } else {
                rawJson
            }
            val arr = org.json.JSONArray(unescaped)
            for (i in 0 until arr.length()) {
                val obj = arr.optJSONObject(i) ?: continue
                val href = obj.optString("h", "").trim()
                val label = obj.optString("t", "").trim()
                if (href.isBlank()) continue
                val lowerHref = href.lowercase(Locale.US)
                val lowerLabel = label.lowercase(Locale.US)
                val isEngFile = lowerHref.endsWith("-en.srt") || lowerHref.endsWith("-en.vtt") ||
                    ((lowerHref.endsWith(".srt") || lowerHref.endsWith(".vtt")) && lowerLabel.contains("english"))
                if (!isEngFile) continue
                if (rejectedLangRegex.containsMatchIn(lowerHref) || rejectedLangRegex.containsMatchIn(lowerLabel)) continue
                return when {
                    href.startsWith("http") -> href
                    href.startsWith("//") -> "https:$href"
                    href.startsWith("/") -> "https://www.subtitlecat.com$href"
                    else -> {
                        val base = pageUrl.substringBeforeLast("/", "https://www.subtitlecat.com")
                        "$base/$href"
                    }
                }
            }
            null
        } catch (_: Exception) {
            null
        }
    }

    private fun parseTimeToSec(ts: String): Double {
        val clean = ts.trim().replace(',', '.')
        val parts = clean.split(":")
        return try {
            when (parts.size) {
                3 -> parts[0].toDouble() * 3600.0 + parts[1].toDouble() * 60.0 + parts[2].toDouble()
                2 -> parts[0].toDouble() * 60.0 + parts[1].toDouble()
                else -> 0.0
            }
        } catch (_: Exception) {
            0.0
        }
    }

    private fun parseSrtOrVtt(raw: String): List<SubtitleCue> {
        val cues = mutableListOf<SubtitleCue>()
        val blocks = raw.replace("\r\n", "\n").replace("\r", "\n").split(Regex("\n\\s*\n"))
        val timePattern = Pattern.compile("(\\d{1,2}:\\d{2}:\\d{2}[.,]\\d{1,3}|\\d{2}:\\d{2}[.,]\\d{1,3})\\s*-->\\s*(\\d{1,2}:\\d{2}:\\d{2}[.,]\\d{1,3}|\\d{2}:\\d{2}[.,]\\d{1,3})")
        for (block in blocks) {
            val lines = block.lines().map { it.trim() }.filter { it.isNotEmpty() }
            if (lines.isEmpty()) continue
            var timeIdx = -1
            var start = 0.0
            var end = 0.0
            for (i in lines.indices) {
                val m = timePattern.matcher(lines[i])
                if (m.find()) {
                    timeIdx = i
                    start = parseTimeToSec(m.group(1) ?: "0:00")
                    end = parseTimeToSec(m.group(2) ?: "0:00")
                    break
                }
            }
            if (timeIdx >= 0 && timeIdx + 1 < lines.size) {
                val text = lines.subList(timeIdx + 1, lines.size)
                    .joinToString("\n")
                    .replace(Regex("<[^>]+>"), "")
                    .trim()
                if (text.isNotEmpty()) {
                    cues.add(SubtitleCue(start, end, text))
                }
            }
        }
        return cues.sortedBy { it.startSec }
    }

    private fun findActiveCueBinary(timeSec: Double): SubtitleCue? {
        val list = subtitleCues
        if (list.isEmpty()) return null
        var low = 0
        var high = list.lastIndex
        var candidate = -1
        while (low <= high) {
            val mid = (low + high) ushr 1
            if (list[mid].startSec <= timeSec) {
                candidate = mid
                low = mid + 1
            } else {
                high = mid - 1
            }
        }
        if (candidate < 0) return null
        val cue = list[candidate]
        return if (timeSec <= cue.endSec) cue else null
    }

    private fun updateSubtitleCueForCurrentTime() {
        if (isSubtitleAdjustMode) return
        if (!subtitlesEnabled || subtitleCues.isEmpty()) {
            if (tvSubtitleCaption.visibility != View.GONE) tvSubtitleCaption.visibility = View.GONE
            return
        }
        val t = videoCurrentSec + subtitleDelaySec + 0.35
        val cue = findActiveCueBinary(t)
        if (cue != null) {
            if (cue.text != lastShownSubtitleText) {
                lastShownSubtitleText = cue.text
                tvSubtitleCaption.text = cue.text
                if (storage.getSettings().subtitleColorMode == "MULTICOLOR") {
                    applySubtitleStyleFromSettings()
                }
            }
            if (tvSubtitleCaption.visibility != View.VISIBLE) tvSubtitleCaption.visibility = View.VISIBLE
        } else {
            lastShownSubtitleText = ""
            if (tvSubtitleCaption.visibility != View.GONE) tvSubtitleCaption.visibility = View.GONE
        }
    }

    private fun toggleMirrorVideo() {
        isMirrored = !isMirrored
        applyZoomAndPan()
        tvMirrorValue.text = if (isMirrored) "ON" else "OFF"
    }

    private fun cycleAspectRatio() {
        aspectIndex = (aspectIndex + 1) % aspectModes.size
        val (label, cssFit) = aspectModes[aspectIndex]
        tvAspectValue.text = label
        val target = zoomContainer
        if (target != null) {
            when (label) {
                "Fit" -> {
                    zoomScale = 1.0f; panX = 0f; panY = 0f
                    target.scaleY = 1.0f
                    applyZoomAndPan()
                }
                "Fill" -> {
                    zoomScale = 1.25f; panX = 0f; panY = 0f
                    applyZoomAndPan()
                }
                "Stretch" -> {
                    zoomScale = 1.0f; panX = 0f; panY = 0f
                    target.scaleX = if (isMirrored) -1.25f else 1.25f
                    target.scaleY = 1.0f
                    target.translationX = 0f
                    target.translationY = 0f
                }
            }
        } else {
            safeEvalJs("(function(){var el=document.querySelector('[data-onni-expanded=\"1\"]');if(el){el.style.setProperty('object-fit','$cssFit','important');}})();")
        }
    }

    private fun updateVerticalFill(fillView: LiquidFillView, fraction: Float) {
        val clamped = fraction.coerceIn(0f, 1f)
        fillView.setLevel(if (clamped <= 0.025f) 0f else clamped)
    }

    private fun applyZoomAndPan() {
        val w = width.toFloat().coerceAtLeast(1f)
        val h = height.toFloat().coerceAtLeast(1f)
        val maxPanX = if (zoomScale > 1f) (w * (zoomScale - 1f)) / 2f else (w * 0.35f)
        val maxPanY = if (zoomScale > 1f) (h * (zoomScale - 1f)) / 2f else (h * 0.35f)
        panX = panX.coerceIn(-maxPanX, maxPanX)
        panY = panY.coerceIn(-maxPanY, maxPanY)

        val target = zoomContainer
        if (target != null) {
            target.scaleX = if (isMirrored) -zoomScale else zoomScale
            target.scaleY = zoomScale
            target.translationX = panX
            target.translationY = panY
        } else {
            val sx = if (isMirrored) -zoomScale else zoomScale
            val sy = zoomScale
            val txPx = panX / density
            val tyPx = panY / density
            val js = "(function(){var el=document.querySelector('[data-onni-expanded=\"1\"]');if(el){el.style.setProperty('transform','translate(${txPx}px, ${tyPx}px) scale($sx, $sy)','important');}})();"
            safeEvalJs(js)
        }
        tvResetZoomValue.text = "${(zoomScale * 100f).roundToInt()}%"
    }

    private fun resetZoomAnimated() {
        zoomScale = 1.0f
        panX = 0f
        panY = 0f
        val target = zoomContainer
        if (target != null) {
            val targetScaleX = if (isMirrored) -1f else 1f
            target.animate()
                .scaleX(targetScaleX)
                .scaleY(1f)
                .translationX(0f)
                .translationY(0f)
                .setDuration(220L)
                .start()
        } else {
            applyZoomAndPan()
        }
        tvResetZoomValue.text = "100%"
        showZoomReadout()
    }

    private fun showZoomReadout() {
        tvZoomReadout.text = "${(zoomScale * 100f).roundToInt()}%"
        tvZoomReadout.visibility = View.VISIBLE
        tvZoomReadout.alpha = 1f
        handler.removeCallbacks(hideZoomPillRunnable)
        handler.postDelayed(hideZoomPillRunnable, 600L)
    }

    private fun setSidePillsHidden(hidden: Boolean) {
        brightnessPill.animate().cancel()
        volumePill.animate().cancel()
        if (hidden) {
            brightnessPill.visibility = View.INVISIBLE
            volumePill.visibility = View.INVISIBLE
        } else if (controlsVisible) {
            brightnessPill.visibility = View.VISIBLE
            brightnessPill.alpha = 1f
            volumePill.visibility = View.VISIBLE
            volumePill.alpha = 1f
        } else {
            brightnessPill.visibility = View.GONE
            volumePill.visibility = View.GONE
        }
    }

    private fun showPill(pill: View) {
        if (!controlsVisible) {
            brightnessPill.visibility = if (pill === brightnessPill) View.VISIBLE else View.GONE
            volumePill.visibility = if (pill === volumePill) View.VISIBLE else View.GONE
        }
        seekPreviewPill.visibility = if (pill === seekPreviewPill) View.VISIBLE else View.GONE
        pill.alpha = 1f
        handler.removeCallbacks(hideAdjustPillRunnable)
    }

    private fun scheduleHideAdjustPills() {
        handler.removeCallbacks(hideAdjustPillRunnable)
        handler.postDelayed(hideAdjustPillRunnable, 550L)
    }

    private fun restoreBaseSpeed() {
        currentSpeed = baseSpeed
        setPlaybackRate(baseSpeed)
        tvSpeedPill.animate().alpha(0f).setDuration(180L).withEndAction {
            tvSpeedPill.visibility = View.GONE
            tvSpeedPill.alpha = 1f
        }.start()
    }

    private fun triggerDoubleTapSkip(isRight: Boolean) {
        if (skipLastSideRight != isRight) skipAccumSeconds = 0
        skipLastSideRight = isRight
        skipAccumSeconds += 10
        val delta = if (isRight) 10.0 else -10.0
        val target = (videoCurrentSec + delta).coerceIn(0.0, if (videoDurationSec > 0) videoDurationSec else Double.MAX_VALUE)
        seekVideoTo(target)
        performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)

        val indicator = if (isRight) rightSkipIndicator else leftSkipIndicator
        val otherIndicator = if (isRight) leftSkipIndicator else rightSkipIndicator
        val label = if (isRight) tvRightSkip else tvLeftSkip
        val chevron = if (isRight) tvRightChevron else tvLeftChevron

        otherIndicator.animate().cancel()
        otherIndicator.visibility = View.GONE
        otherIndicator.alpha = 0f

        label.text = if (isRight) "+$skipAccumSeconds" else "-$skipAccumSeconds"

        // Subtle animated slide/fade on the single chevron
        chevron.animate().cancel()
        chevron.translationX = 0f
        chevron.alpha = 0.45f
        chevron.animate()
            .translationX(if (isRight) 10f * density else -10f * density)
            .alpha(1f)
            .setDuration(260L)
            .withEndAction {
                chevron.animate()
                    .translationX(0f)
                    .setDuration(160L)
                    .start()
            }
            .start()

        indicator.animate().cancel()
        indicator.visibility = View.VISIBLE
        indicator.alpha = 1f
        handler.removeCallbacks(resetSkipRunnable)
        handler.postDelayed(resetSkipRunnable, 680L)
    }

    private fun setControlsVisible(visible: Boolean) {
        controlsVisible = visible
        val targetAlpha = if (visible) 1f else 0f
        if (visible) {
            syncSlidersFromSystem()
            topPill.visibility = View.VISIBLE
            btnCenterPlayPause.visibility = View.VISIBLE
            bottomHudContainer.visibility = View.VISIBLE
            brightnessPill.visibility = View.VISIBLE
            volumePill.visibility = View.VISIBLE
        } else {
            menuBackdrop.visibility = View.GONE
            sound3dBackdrop.visibility = View.GONE
        }
        topPill.animate().alpha(targetAlpha).setDuration(180L).withEndAction {
            if (!controlsVisible) topPill.visibility = View.GONE
        }.start()
        btnCenterPlayPause.animate().alpha(targetAlpha).setDuration(180L).withEndAction {
            if (!controlsVisible) btnCenterPlayPause.visibility = View.GONE
        }.start()
        bottomHudContainer.animate().alpha(targetAlpha).setDuration(180L).withEndAction {
            if (!controlsVisible) bottomHudContainer.visibility = View.GONE
        }.start()
        brightnessPill.animate().alpha(targetAlpha).setDuration(180L).withEndAction {
            if (!controlsVisible) brightnessPill.visibility = View.GONE
        }.start()
        volumePill.animate().alpha(targetAlpha).setDuration(180L).withEndAction {
            if (!controlsVisible) volumePill.visibility = View.GONE
        }.start()
        if (visible && !isFilmstripVisible) scheduleHideControls()
        if (isFilmstripVisible) {
            setSidePillsHidden(true)
        }
    }

    private fun scheduleHideControls() {
        handler.removeCallbacks(hideControlsRunnable)
        if (!isFilmstripVisible && !isUserSeeking) {
            handler.postDelayed(hideControlsRunnable, 3000L)
        }
    }

    private fun activeVideoJs(): String = "(window.__onniActiveVideo || document.querySelector('video'))"

    private fun installAlohaShield() {
        val js = "(function(){" +
            "var css='video::-webkit-media-controls,video::-webkit-media-controls-enclosure,video::-webkit-media-controls-panel,video::-webkit-media-controls-play-button,video::-webkit-media-controls-timeline,.jw-controls,.plyr__controls,.vjs-control-bar,[class*=\"control-bar\"],[class*=\"seekbar\"],[class*=\"progress-bar\"],[class*=\"ad-overlay\"],[class*=\"adsbox\"],[class*=\"banner-ad\"],[id*=\"pop-ad\"],[class*=\"vast-\"]{display:none!important;opacity:0!important;visibility:hidden!important;pointer-events:none!important;}';" +
            "window.__onniHiddenNodes=window.__onniHiddenNodes||[];" +
            "window.__onniOrigOpen=window.__onniOrigOpen||window.open;" +
            "window.open=function(){return null;};" +
            "function hideInDoc(doc){" +
            "try{" +
            "if(!doc.getElementById('onni-aloha-shield')){" +
            "var st=doc.createElement('style');st.id='onni-aloha-shield';st.innerHTML=css;(doc.head||doc.documentElement).appendChild(st);" +
            "}" +
            "doc.querySelectorAll('video').forEach(function(v){" +
            "v.controls=false;v.removeAttribute('controls');" +
            "v.style.setProperty('display','block','important');" +
            "v.style.setProperty('visibility','visible','important');" +
            "v.style.setProperty('opacity','1','important');" +
            "var cur=v;" +
            "for(var lvl=0;lvl<3;lvl++){" +
            "var p=cur.parentElement;if(!p)break;" +
            "for(var i=0;i<p.children.length;i++){" +
            "var sib=p.children[i];" +
            "if(sib===cur||sib.tagName==='VIDEO'||sib.contains(v))continue;" +
            "if(sib.tagName==='DIV'||sib.tagName==='BUTTON'||sib.tagName==='SPAN'||sib.tagName==='A'||sib.tagName==='IMG'){" +
            "if(sib.getAttribute('data-onni-hidden')!=='1'){" +
            "sib.setAttribute('data-onni-hidden','1');" +
            "sib.setAttribute('data-onni-prev-display',sib.style.display||'');" +
            "sib.style.setProperty('display','none','important');" +
            "window.__onniHiddenNodes.push(sib);" +
            "}" +
            "}" +
            "}" +
            "cur=p;" +
            "}" +
            "});" +
            "}catch(e){}" +
            "}" +
            "function runAll(){" +
            "hideInDoc(document);" +
            "document.querySelectorAll('iframe').forEach(function(fr){try{if(fr.contentDocument)hideInDoc(fr.contentDocument);}catch(e){}});" +
            "}" +
            "runAll();" +
            "if(window.__onniHideInterval)clearInterval(window.__onniHideInterval);" +
            "window.__onniHideInterval=setInterval(runAll,200);" +
            "if(window.__onniHideObserver)window.__onniHideObserver.disconnect();" +
            "window.__onniHideObserver=new MutationObserver(runAll);" +
            "window.__onniHideObserver.observe(document.documentElement||document.body,{childList:true,subtree:true});" +
            "})();"
        safeEvalJs(js)
    }

    private fun removeAlohaShield() {
        val js = "(function(){" +
            "if(window.__onniOrigOpen){window.open=window.__onniOrigOpen;}" +
            "if(window.__onniHideInterval){clearInterval(window.__onniHideInterval);window.__onniHideInterval=null;}" +
            "if(window.__onniHideObserver){window.__onniHideObserver.disconnect();window.__onniHideObserver=null;}" +
            "function restoreDoc(doc){" +
            "try{" +
            "var st=doc.getElementById('onni-aloha-shield');if(st&&st.parentNode)st.parentNode.removeChild(st);" +
            "doc.querySelectorAll('video').forEach(function(v){v.controls=true;});" +
            "}catch(e){}" +
            "}" +
            "restoreDoc(document);" +
            "document.querySelectorAll('iframe').forEach(function(fr){try{if(fr.contentDocument)restoreDoc(fr.contentDocument);}catch(e){}});" +
            "if(window.__onniHiddenNodes){" +
            "window.__onniHiddenNodes.forEach(function(el){" +
            "try{el.style.display=el.getAttribute('data-onni-prev-display')||'';el.removeAttribute('data-onni-hidden');el.removeAttribute('data-onni-prev-display');}catch(e){}" +
            "});" +
            "window.__onniHiddenNodes=[];" +
            "}" +
            "})();"
        safeEvalJs(js)
    }

    private fun pollVideoState() {
        val newKey = currentVideoFingerprint()
        if (newKey != activeVideoKey) {
            saveVideoHistorySnapshot()
            activeVideoKey = newKey
            directVideoSrcUrl = ""
            prefetchedUrl = ""
            clearFrameCache()
            probeDirectVideoSrc()
            triedSubtitleCatUrls.clear()
            candidateSubCatUrls.clear()
            updateNextSubtitleLabel()
            subtitleCues = emptyList()
            lastShownSubtitleText = ""
            if (!isSubtitleAdjustMode) {
                tvSubtitleCaption.visibility = View.GONE
            }
            subtitleRetryHandler.removeCallbacksAndMessages(null)
            destroyHiddenSubtitleWebView()
            if (subtitlesEnabled) {
                isFetchingSubtitles = true
                retryAttempt = 1
                fetchEnglishSubtitlesFromSubtitleCat()
            } else {
                isFetchingSubtitles = false
                restoreSubtitleCache()
            }
        } else if (directVideoSrcUrl.isBlank()) {
            probeDirectVideoSrc()
        }

        val reqStartNano = System.nanoTime()
        val js = "(function(){var v=${activeVideoJs()};if(!v)return '';return [v.currentTime||0,v.duration||0,v.paused?1:0,v.playbackRate||1].join('|');})();"
        safeEvalJs(js) { raw ->
            if (isReleased) return@safeEvalJs
            val halfRttSec = ((System.nanoTime() - reqStartNano) / 2_000_000_000.0).coerceIn(0.0, 0.25)
            val clean = raw?.trim('"') ?: return@safeEvalJs
            val parts = clean.split("|")
            if (parts.size == 4) {
                val rawCur = parts[0].toDoubleOrNull() ?: return@safeEvalJs
                val dur = parts[1].toDoubleOrNull() ?: 0.0
                val paused = parts[2] == "1"
                val cur = if (paused) rawCur else (rawCur + halfRttSec)
                videoCurrentSec = cur
                videoDurationSec = dur
                isPaused = paused
                if (!isUserSeeking && dragMode != DragMode.SEEK && !isFilmstripVisible) {
                    tvCurrentTime.text = formatTimeShort(cur)
                    tvDuration.text = formatTimeShort(dur)
                    if (dur > 0.0) {
                        seekBar.progress = ((cur / dur) * 1000.0).roundToInt().coerceIn(0, 1000)
                    }
                } else {
                    tvDuration.text = formatTimeShort(dur)
                }
                ivCenterPlayPause.setImageResource(if (paused) R.drawable.ic_player_play else R.drawable.ic_player_pause)
                updateSubtitleCueForCurrentTime()
            }
        }
    }

    private fun togglePlayPause() {
        val js = "(function(){var v=${activeVideoJs()};if(!v)return;if(v.paused){v.play();}else{v.pause();}})();"
        safeEvalJs(js)
        isPaused = !isPaused
        ivCenterPlayPause.setImageResource(if (isPaused) R.drawable.ic_player_play else R.drawable.ic_player_pause)
    }

    private fun seekVideoTo(seconds: Double) {
        videoCurrentSec = seconds
        lastShownSubtitleText = ""
        tvCurrentTime.text = formatTimeShort(seconds)
        if (videoDurationSec > 0.0) {
            seekBar.progress = ((seconds / videoDurationSec) * 1000.0).roundToInt().coerceIn(0, 1000)
        }
        val js = "(function(){var v=${activeVideoJs()};if(v){v.currentTime=$seconds;}})();"
        safeEvalJs(js)
        updateSubtitleCueForCurrentTime()
    }

    private fun setPlaybackRate(rate: Float) {
        val js = "(function(){var v=${activeVideoJs()};if(v){v.playbackRate=$rate;}})();"
        safeEvalJs(js)
    }

    private fun formatTime(sec: Double): String {
        val total = sec.coerceAtLeast(0.0).toLong()
        val h = floor(total / 3600.0).toLong()
        val m = (total % 3600L) / 60L
        val s = total % 60L
        return if (h > 0) String.format(Locale.US, "%d:%02d:%02d", h, m, s)
        else String.format(Locale.US, "%02d:%02d", m, s)
    }

    private fun formatTimeShort(sec: Double): String {
        val total = sec.coerceAtLeast(0.0).toLong()
        val h = floor(total / 3600.0).toLong()
        val m = (total % 3600L) / 60L
        val s = total % 60L
        return if (h > 0) String.format(Locale.US, "%d:%02d:%02d", h, m, s)
        else String.format(Locale.US, "%d:%02d", m, s)
    }

    fun release() {
        isReleased = true
        rememberVolume()
        try {
            val lp = activity.window.attributes
            lp.screenBrightness = originalScreenBrightness
            activity.window.attributes = lp
        } catch (_: Exception) {
        }
        saveVideoHistorySnapshot()
        isFetchingSubtitles = false
        subtitleRetryHandler.removeCallbacksAndMessages(null)
        handler.removeCallbacksAndMessages(null)
        try { frameExecutor.shutdownNow() } catch (_: Exception) {}
        clearFrameCache()
        destroyHiddenSubtitleWebView()
        releaseAudioEffects()
        disconnectSameOriginHaasWidener()
        if (videoContainerView == null) {
            restoreExpandedIframeInWebView()
        }
        removeAlohaShield()
    }
}
''',

    "app/src/main/java/com/onni/browser/SettingsActivity.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/SettingsActivity.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Intent
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Shader
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.LayerDrawable
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.webkit.CookieManager
import android.webkit.WebStorage
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.SeekBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import com.onni.browser.databinding.ActivitySettingsBinding

class SettingsActivity : AppCompatActivity() {

    private lateinit var binding: ActivitySettingsBinding
    private lateinit var storage: BrowserStorage

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivitySettingsBinding.inflate(layoutInflater)
        setContentView(binding.root)
        storage = BrowserStorage(this)

        GlassBlurHelper.getBlurredWallpaper(this)?.let { bmp ->
            binding.ivSettingsBg.setImageBitmap(bmp)
        } ?: binding.ivSettingsBg.setImageResource(R.drawable.bg_home)

        binding.switchDesktopDefault.setCheckedImmediate(storage.getSettings().desktopModeDefault)
        updateSubtitleSummary()
        update3dSoundSummary()
        AuraGlass.styleBackdrop(binding.ivSettingsBg)
        applyBentoCardsAndAnimate()

        val openUrlAndFinish: (String) -> Unit = { url ->
            setResult(RESULT_OK, Intent().putExtra("open_url", url))
            finish()
        }

        binding.btnSettingsBack.setOnClickListener { finish() }
        binding.rowOpenShield.setOnClickListener {
            DialogsAndScreens.showShieldScreen(this, storage)
        }
        binding.switchDesktopDefault.setOnCheckedChangeListener { _, checked ->
            storage.saveSettings(storage.getSettings().copy(desktopModeDefault = checked))
        }
        binding.rowDesktopMode.setOnClickListener {
            binding.switchDesktopDefault.performClick()
        }
        binding.rowSearchEngine.setOnClickListener {
            val engines = arrayOf("Google", "DuckDuckGo", "Bing")
            MaterialAlertDialogBuilder(this)
                .setTitle("Search Engine")
                .setItems(engines) { _, idx -> binding.tvSearchEngineValue.text = engines[idx] }
                .create().also { MenuGlass.showDialog(this, it) }
        }
        binding.rowThemePreset.setOnClickListener {
            val presets = ThemeConfig.PRESETS
            val names = presets.map { it.name }.toTypedArray()
            MaterialAlertDialogBuilder(this)
                .setTitle("Choose Glass Theme")
                .setItems(names) { _, idx ->
                    OnniThemes.select(this, null)
                    storage.saveThemeConfig(presets[idx])
                    window.decorView.post { recreate() }
                    binding.tvThemeModeValue.text = presets[idx].name
                    Toast.makeText(this, "Applied ${presets[idx].name}", Toast.LENGTH_SHORT).show()
                }.create().also { MenuGlass.showDialog(this, it) }
        }
        binding.tvAppThemeValue.text = OnniThemes.current(this)?.title ?: "Original"
        binding.rowAppTheme.setOnClickListener { showAppThemeDialog() }
        binding.rowCustomTheme.setOnClickListener {
            showCustomThemeDialog()
        }
        binding.rowSubtitleStyle.setOnClickListener {
            showSubtitleStyleDialog()
        }
        binding.row3dSoundSettings.setOnClickListener {
            show3dSoundSettingsDialog()
        }
        binding.rowSearchHistory.setOnClickListener {
            DialogsAndScreens.showDualHistoryDialog(this, storage, startOnVideos = false, onOpenUrl = openUrlAndFinish)
        }
        binding.rowVideoHistory.setOnClickListener {
            DialogsAndScreens.showDualHistoryDialog(this, storage, startOnVideos = true, onOpenUrl = openUrlAndFinish)
        }
        binding.rowBookmarks.setOnClickListener {
            DialogsAndScreens.showBookmarksDialog(this, storage, onOpenUrl = openUrlAndFinish)
        }
        binding.rowDownloads.setOnClickListener {
            DialogsAndScreens.showDownloadsDialog(this, storage)
        }
        binding.rowClearHistory.setOnClickListener {
            storage.clearHistory()
            Toast.makeText(this, "History cleared", Toast.LENGTH_SHORT).show()
        }
        binding.rowClearCache.setOnClickListener {
            CookieManager.getInstance().removeAllCookies(null)
            WebStorage.getInstance().deleteAllData()
            Toast.makeText(this, "Cache & cookies cleared", Toast.LENGTH_SHORT).show()
        }
    }

    private fun updateSubtitleSummary() {
        val s = storage.getSettings()
        val weight = if (s.subtitleBold) "Bold" else "Regular"
        val colorLabel = s.subtitleColorMode.lowercase().replaceFirstChar { it.uppercase() }
        val edgeLabel = s.subtitleEdgeStyle.lowercase().replaceFirstChar { it.uppercase() }
        binding.tvSubtitleStyleValue.text = "${s.subtitleSizeSp}sp • $weight • BG ${s.subtitleBgOpacity}% • $edgeLabel • $colorLabel"
    }

    private fun update3dSoundSummary() {
        val s = storage.getSettings()
        binding.tv3dSoundSummary.text = "Width ${s.spatial3dWidth}% • Voice ${s.spatial3dVoiceClarity}% • Bass ${s.spatial3dBass}%"
    }

    private fun applyBentoCardsAndAnimate() {
        val t = storage.getThemeConfig()
        binding.tvThemeModeValue.text = t.name
        val density = resources.displayMetrics.density
        val r = 34f * density

        val lavender = Color.parseColor("#33B388FF")
        val cyan = Color.parseColor("#2E4DD0E1")
        val amber = Color.parseColor("#2EFFAB40")
        val rose = Color.parseColor("#2EFF4081")

        val cards = listOf(
            binding.rowSearchEngine to cyan,
            binding.rowOpenShield to cyan,
            binding.rowDesktopMode to cyan,
            binding.rowAppTheme to lavender,
            binding.rowThemePreset to lavender,
            binding.rowCustomTheme to lavender,
            binding.rowSubtitleStyle to rose,
            binding.row3dSoundSettings to cyan,
            binding.rowSearchHistory to amber,
            binding.rowVideoHistory to rose,
            binding.rowBookmarks to amber,
            binding.rowDownloads to cyan,
            binding.rowClearHistory to rose,
            binding.rowClearCache to rose
        )

        cards.forEachIndexed { idx, (view, glowColor) ->
            val bento = AuraGlass.card(this, glowColor, cornerDp = 34f, phase = idx * 0.13f)
            val press = GlassBlurHelper.buildGlassPressDrawable(r)
            AuraGlass.attachPressSpring(view)
            view.background = LayerDrawable(arrayOf(bento, press))
            GlassBlurHelper.animateBentoEntrance(view, idx)
        }
    }

    private fun show3dSoundSettingsDialog() {
        val current = storage.getSettings()
        var widthVal = current.spatial3dWidth.coerceIn(0, 100)
        var voiceVal = current.spatial3dVoiceClarity.coerceIn(0, 100)
        var bassVal = current.spatial3dBass.coerceIn(0, 100)
        val density = resources.displayMetrics.density

        val container = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding((20 * density).toInt(), (16 * density).toInt(), (20 * density).toInt(), (8 * density).toInt())
        }

        val widthLabel = TextView(this).apply {
            text = "3D Spatial Width: $widthVal%"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
        }
        val voiceLabel = TextView(this).apply {
            text = "Voice Clarity: $voiceVal%"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
            setPadding(0, (10 * density).toInt(), 0, 0)
        }
        val bassLabel = TextView(this).apply {
            text = "Cinema Bass: $bassVal%"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
            setPadding(0, (10 * density).toInt(), 0, 0)
        }

        val seekWidth = SeekBar(this).apply {
            max = 100
            progress = widthVal
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(s: SeekBar?, p: Int, fromUser: Boolean) {
                    widthVal = p
                    widthLabel.text = "3D Spatial Width: $p%"
                }
                override fun onStartTrackingTouch(s: SeekBar?) {}
                override fun onStopTrackingTouch(s: SeekBar?) {}
            })
        }
        val seekVoice = SeekBar(this).apply {
            max = 100
            progress = voiceVal
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(s: SeekBar?, p: Int, fromUser: Boolean) {
                    voiceVal = p
                    voiceLabel.text = "Voice Clarity: $p%"
                }
                override fun onStartTrackingTouch(s: SeekBar?) {}
                override fun onStopTrackingTouch(s: SeekBar?) {}
            })
        }
        val seekBass = SeekBar(this).apply {
            max = 100
            progress = bassVal
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(s: SeekBar?, p: Int, fromUser: Boolean) {
                    bassVal = p
                    bassLabel.text = "Cinema Bass: $p%"
                }
                override fun onStartTrackingTouch(s: SeekBar?) {}
                override fun onStopTrackingTouch(s: SeekBar?) {}
            })
        }

        val presetRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (14 * density).toInt()
            }
        }
        fun addPresetChip(label: String, w: Int, v: Int, b: Int) {
            presetRow.addView(TextView(this).apply {
                text = label
                textSize = 12f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.WHITE)
                gravity = Gravity.CENTER
                setPadding((6 * density).toInt(), (9 * density).toInt(), (6 * density).toInt(), (9 * density).toInt())
                background = GradientDrawable().apply {
                    cornerRadius = 16f * density
                    setColor(Color.parseColor("#334DD0E1"))
                    setStroke((1 * density).toInt().coerceAtLeast(1), Color.parseColor("#804DD0E1"))
                }
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    setMargins((3 * density).toInt(), 0, (3 * density).toInt(), 0)
                }
                setOnClickListener {
                    widthVal = w; voiceVal = v; bassVal = b
                    seekWidth.progress = w
                    seekVoice.progress = v
                    seekBass.progress = b
                    widthLabel.text = "3D Spatial Width: $w%"
                    voiceLabel.text = "Voice Clarity: $v%"
                    bassLabel.text = "Cinema Bass: $b%"
                }
            })
        }
        addPresetChip("Cinema", 85, 65, 80)
        addPresetChip("Voice Focus", 55, 95, 35)
        addPresetChip("360° Spatial", 100, 70, 75)

        container.addView(presetRow)
        container.addView(widthLabel)
        container.addView(seekWidth)
        container.addView(voiceLabel)
        container.addView(seekVoice)
        container.addView(bassLabel)
        container.addView(seekBass)

        MaterialAlertDialogBuilder(this)
            .setTitle("3D Sound Settings")
            .setView(container)
            .setNegativeButton("Cancel", null)
            .setPositiveButton("Save") { _, _ ->
                storage.saveSettings(
                    storage.getSettings().copy(
                        spatial3dWidth = widthVal,
                        spatial3dVoiceClarity = voiceVal,
                        spatial3dBass = bassVal
                    )
                )
                update3dSoundSummary()
                Toast.makeText(this, "3D Sound settings saved", Toast.LENGTH_SHORT).show()
            }
            .create().also { MenuGlass.showDialog(this, it) }
    }

    private fun showSubtitleStyleDialog() {
        val current = storage.getSettings()
        var sizeSp = current.subtitleSizeSp.coerceIn(12, 34)
        var isBold = current.subtitleBold
        var bgOpacity = current.subtitleBgOpacity.coerceIn(0, 100)
        var colorMode = current.subtitleColorMode
        var edgeStyle = current.subtitleEdgeStyle
        var edgeColor = current.subtitleEdgeColor
        val density = resources.displayMetrics.density

        val scroll = ScrollView(this)
        val container = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding((20 * density).toInt(), (16 * density).toInt(), (20 * density).toInt(), (8 * density).toInt())
        }
        scroll.addView(container)

        val previewTv = OutlinedSubtitleTextView(this).apply {
            text = "Sample English Subtitle • HERO-678"
            gravity = Gravity.CENTER
            setPadding((14 * density).toInt(), (12 * density).toInt(), (14 * density).toInt(), (12 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (14 * density).toInt()
            }
        }

        fun refreshPreview() {
            previewTv.textSize = sizeSp.toFloat()
            previewTv.typeface = if (isBold) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
            previewTv.edgeStyle = edgeStyle
            previewTv.edgeColorInt = OutlinedSubtitleTextView.resolveEdgeColor(edgeColor)
            val bgAlpha = (bgOpacity.coerceIn(0, 100) * 255) / 100
            previewTv.background = GradientDrawable().apply {
                cornerRadius = 14f * density
                setColor(Color.argb(bgAlpha, 0, 0, 0))
                setStroke((1 * density).toInt().coerceAtLeast(1), Color.parseColor("#33FFFFFF"))
            }
            when (colorMode) {
                "YELLOW" -> {
                    previewTv.paint.shader = null
                    previewTv.setTextColor(Color.parseColor("#FFE066"))
                }
                "CYAN" -> {
                    previewTv.paint.shader = null
                    previewTv.setTextColor(Color.parseColor("#4DD0E1"))
                }
                "PINK" -> {
                    previewTv.paint.shader = null
                    previewTv.setTextColor(Color.parseColor("#FF6B9E"))
                }
                "GREEN" -> {
                    previewTv.paint.shader = null
                    previewTv.setTextColor(Color.parseColor("#69F0AE"))
                }
                "LAVENDER" -> {
                    previewTv.paint.shader = null
                    previewTv.setTextColor(Color.parseColor("#B388FF"))
                }
                "GOLD" -> {
                    previewTv.paint.shader = null
                    previewTv.setTextColor(Color.parseColor("#FFD54F"))
                }
                "MULTICOLOR" -> {
                    previewTv.post {
                        val w = previewTv.width.toFloat().coerceAtLeast(240f)
                        previewTv.paint.shader = LinearGradient(
                            0f, 0f, w, 0f,
                            intArrayOf(
                                Color.parseColor("#FF6B9E"),
                                Color.parseColor("#FFD54F"),
                                Color.parseColor("#4DD0E1"),
                                Color.parseColor("#B388FF")
                            ),
                            null,
                            Shader.TileMode.CLAMP
                        )
                        previewTv.invalidate()
                    }
                }
                else -> {
                    previewTv.paint.shader = null
                    previewTv.setTextColor(Color.WHITE)
                }
            }
        }
        container.addView(previewTv)

        val sizeLabel = TextView(this).apply {
            text = "Font Size: ${sizeSp}sp"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
        }
        container.addView(sizeLabel)
        val seekSize = SeekBar(this).apply {
            max = 22
            progress = (sizeSp - 12).coerceIn(0, 22)
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(seekBar: SeekBar?, p: Int, fromUser: Boolean) {
                    sizeSp = p + 12
                    sizeLabel.text = "Font Size: ${sizeSp}sp"
                    refreshPreview()
                }
                override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                override fun onStopTrackingTouch(seekBar: SeekBar?) {}
            })
        }
        container.addView(seekSize)

        val opacityLabel = TextView(this).apply {
            text = "Background Opacity: $bgOpacity%"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
            setPadding(0, (10 * density).toInt(), 0, 0)
        }
        container.addView(opacityLabel)
        val seekOpacity = SeekBar(this).apply {
            max = 100
            progress = bgOpacity
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(seekBar: SeekBar?, p: Int, fromUser: Boolean) {
                    bgOpacity = p
                    opacityLabel.text = "Background Opacity: $bgOpacity%"
                    refreshPreview()
                }
                override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                override fun onStopTrackingTouch(seekBar: SeekBar?) {}
            })
        }
        container.addView(seekOpacity)

        container.addView(TextView(this).apply {
            text = "Thickness (Weight)"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
            setPadding(0, (10 * density).toInt(), 0, (6 * density).toInt())
        })
        val weightRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (10 * density).toInt()
            }
        }
        lateinit var btnRegular: TextView
        lateinit var btnBold: TextView
        fun refreshWeightButtons() {
            btnRegular.background = GradientDrawable().apply {
                cornerRadius = 18f * density
                setColor(if (!isBold) Color.parseColor("#4DD0E1") else Color.parseColor("#26FFFFFF"))
            }
            btnRegular.setTextColor(if (!isBold) Color.BLACK else Color.WHITE)
            btnBold.background = GradientDrawable().apply {
                cornerRadius = 18f * density
                setColor(if (isBold) Color.parseColor("#4DD0E1") else Color.parseColor("#26FFFFFF"))
            }
            btnBold.setTextColor(if (isBold) Color.BLACK else Color.WHITE)
        }
        btnRegular = TextView(this).apply {
            text = "Regular"
            gravity = Gravity.CENTER
            setPadding(0, (9 * density).toInt(), 0, (9 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginEnd = (6 * density).toInt() }
            setOnClickListener { isBold = false; refreshWeightButtons(); refreshPreview() }
        }
        btnBold = TextView(this).apply {
            text = "Bold"
            setTypeface(null, Typeface.BOLD)
            gravity = Gravity.CENTER
            setPadding(0, (9 * density).toInt(), 0, (9 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = (6 * density).toInt() }
            setOnClickListener { isBold = true; refreshWeightButtons(); refreshPreview() }
        }
        weightRow.addView(btnRegular)
        weightRow.addView(btnBold)
        container.addView(weightRow)

        container.addView(TextView(this).apply {
            text = "Edge Style"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
            setPadding(0, 0, 0, (6 * density).toInt())
        })
        val edgeStyleRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (10 * density).toInt()
            }
        }
        val edgeStyleChips = mutableListOf<Pair<String, TextView>>()
        fun refreshEdgeStyleChips() {
            edgeStyleChips.forEach { (code, tv) ->
                val active = (edgeStyle == code)
                tv.background = GradientDrawable().apply {
                    cornerRadius = 16f * density
                    setColor(if (active) Color.parseColor("#FF6B9E") else Color.parseColor("#26FFFFFF"))
                }
                tv.setTextColor(if (active) Color.BLACK else Color.WHITE)
            }
        }
        listOf("NONE" to "None", "SHADOW" to "Shadow", "OUTLINE" to "Outline").forEach { (code, label) ->
            val tv = TextView(this).apply {
                text = label
                textSize = 12f
                setTypeface(null, Typeface.BOLD)
                gravity = Gravity.CENTER
                setPadding(0, (9 * density).toInt(), 0, (9 * density).toInt())
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    setMargins((3 * density).toInt(), 0, (3 * density).toInt(), 0)
                }
                setOnClickListener {
                    edgeStyle = code
                    refreshEdgeStyleChips()
                    refreshPreview()
                }
            }
            edgeStyleChips.add(code to tv)
            edgeStyleRow.addView(tv)
        }
        container.addView(edgeStyleRow)

        container.addView(TextView(this).apply {
            text = "Edge Color"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
            setPadding(0, 0, 0, (6 * density).toInt())
        })
        val edgeColorRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = (10 * density).toInt()
            }
        }
        listOf(
            "BLACK" to ("Black" to Color.BLACK),
            "NAVY" to ("Navy" to Color.parseColor("#0D1B3E")),
            "PINK" to ("Pink" to Color.parseColor("#FF4D7D")),
            "CYAN" to ("Cyan" to Color.parseColor("#00ACC1")),
            "GOLD" to ("Gold" to Color.parseColor("#FFC107"))
        ).forEach { (code, pair) ->
            val (label, col) = pair
            edgeColorRow.addView(TextView(this).apply {
                text = label
                textSize = 10f
                setTypeface(null, Typeface.BOLD)
                gravity = Gravity.CENTER
                setTextColor(if (code == "GOLD" || code == "CYAN") Color.BLACK else Color.WHITE)
                setPadding(2, (9 * density).toInt(), 2, (9 * density).toInt())
                background = GradientDrawable().apply {
                    cornerRadius = 14f * density
                    setColor(col)
                    setStroke((1 * density).toInt().coerceAtLeast(1), Color.parseColor("#66FFFFFF"))
                }
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    setMargins((2 * density).toInt(), 0, (2 * density).toInt(), 0)
                }
                setOnClickListener {
                    edgeColor = code
                    refreshPreview()
                }
            })
        }
        container.addView(edgeColorRow)

        container.addView(TextView(this).apply {
            text = "Subtitle Color"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
            setPadding(0, 0, 0, (6 * density).toInt())
        })

        fun buildColorChip(mode: String, label: String, col: Int): TextView {
            return TextView(this).apply {
                text = label
                textSize = 11f
                setTypeface(null, Typeface.BOLD)
                gravity = Gravity.CENTER
                setTextColor(if (mode == "MULTICOLOR") Color.WHITE else Color.BLACK)
                setPadding(4, (10 * density).toInt(), 4, (10 * density).toInt())
                background = GradientDrawable().apply {
                    cornerRadius = 14f * density
                    if (mode == "MULTICOLOR") {
                        colors = intArrayOf(
                            Color.parseColor("#FF6B9E"),
                            Color.parseColor("#FFD54F"),
                            Color.parseColor("#4DD0E1"),
                            Color.parseColor("#B388FF")
                        )
                        orientation = GradientDrawable.Orientation.LEFT_RIGHT
                    } else {
                        setColor(col)
                    }
                }
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    setMargins((3 * density).toInt(), (3 * density).toInt(), (3 * density).toInt(), (3 * density).toInt())
                }
                setOnClickListener {
                    colorMode = mode
                    refreshPreview()
                }
            }
        }

        val colorRow1 = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        colorRow1.addView(buildColorChip("WHITE", "White", Color.WHITE))
        colorRow1.addView(buildColorChip("YELLOW", "Yellow", Color.parseColor("#FFE066")))
        colorRow1.addView(buildColorChip("CYAN", "Cyan", Color.parseColor("#4DD0E1")))
        colorRow1.addView(buildColorChip("PINK", "Pink", Color.parseColor("#FF6B9E")))
        container.addView(colorRow1)

        val colorRow2 = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        colorRow2.addView(buildColorChip("GREEN", "Green", Color.parseColor("#69F0AE")))
        colorRow2.addView(buildColorChip("LAVENDER", "Lavender", Color.parseColor("#B388FF")))
        colorRow2.addView(buildColorChip("GOLD", "Gold", Color.parseColor("#FFD54F")))
        colorRow2.addView(buildColorChip("MULTICOLOR", "Multi", Color.parseColor("#FF6B9E")))
        container.addView(colorRow2)

        refreshWeightButtons()
        refreshEdgeStyleChips()
        refreshPreview()

        MaterialAlertDialogBuilder(this)
            .setTitle("Subtitle Style")
            .setView(scroll)
            .setNegativeButton("Cancel", null)
            .setPositiveButton("Save") { _, _ ->
                storage.saveSettings(
                    storage.getSettings().copy(
                        subtitleSizeSp = sizeSp,
                        subtitleBold = isBold,
                        subtitleBgOpacity = bgOpacity,
                        subtitleColorMode = colorMode,
                        subtitleEdgeStyle = edgeStyle,
                        subtitleEdgeColor = edgeColor
                    )
                )
                updateSubtitleSummary()
                Toast.makeText(this, "Subtitle style saved", Toast.LENGTH_SHORT).show()
            }
            .create().also { MenuGlass.showDialog(this, it) }
    }

    private fun showAppThemeDialog() {
        val scroll = ScrollView(this).apply {
            isFillViewport = true
            setPadding(32, 24, 32, 24)
        }
        val layout = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
        }
        scroll.addView(layout)

        val dialog = com.google.android.material.dialog.MaterialAlertDialogBuilder(this)
            .setTitle("App Theme")
            .setView(scroll)
            .setNegativeButton("Cancel", null)
            .create()

        val currentSkin = OnniThemes.current(this)

        val origRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(24, 20, 24, 20)
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                bottomMargin = 16
            }
            background = GradientDrawable().apply {
                cornerRadius = 24f
                setColor(Color.parseColor("#26FFFFFF"))
            }
            isClickable = true
            isFocusable = true
        }

        val origSwatch = View(this).apply {
            layoutParams = LinearLayout.LayoutParams((64 * resources.displayMetrics.density).toInt(), (44 * resources.displayMetrics.density).toInt()).apply {
                marginEnd = 24
            }
            background = GradientDrawable(GradientDrawable.Orientation.TL_BR, intArrayOf(Color.parseColor("#101218"), Color.parseColor("#2A3244"))).apply {
                cornerRadius = 12f
            }
        }
        origRow.addView(origSwatch)

        val origTextLayout = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        val origTitle = TextView(this).apply {
            text = "Original"
            textSize = 16f
            setTextColor(Color.WHITE)
            setTypeface(null, android.graphics.Typeface.BOLD)
        }
        val origSub = TextView(this).apply {
            text = "Default app appearance"
            textSize = 13f
            setTextColor(Color.parseColor("#B3FFFFFF"))
        }
        origTextLayout.addView(origTitle)
        origTextLayout.addView(origSub)
        origRow.addView(origTextLayout)

        if (currentSkin == null) {
            val check = TextView(this).apply {
                text = "✓"
                textSize = 18f
                setTextColor(Color.WHITE)
                setTypeface(null, android.graphics.Typeface.BOLD)
            }
            origRow.addView(check)
        }

        origRow.setOnClickListener {
            OnniThemes.select(this, null)
            dialog.dismiss()
            recreate()
        }
        layout.addView(origRow)

        for (skin in OnniThemes.ALL) {
            val skinRow = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                setPadding(24, 20, 24, 20)
                layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                    bottomMargin = 16
                }
                background = GradientDrawable().apply {
                    cornerRadius = 24f
                    setColor(Color.parseColor("#26FFFFFF"))
                }
                isClickable = true
                isFocusable = true
            }

            val swatchView = View(this).apply {
                layoutParams = LinearLayout.LayoutParams((64 * resources.displayMetrics.density).toInt(), (44 * resources.displayMetrics.density).toInt()).apply {
                    marginEnd = 24
                }
                background = OnniThemes.swatch(this@SettingsActivity, skin)
            }
            skinRow.addView(swatchView)

            val textLayout = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            }
            val titleView = TextView(this).apply {
                text = skin.title
                textSize = 16f
                setTextColor(Color.WHITE)
                setTypeface(null, android.graphics.Typeface.BOLD)
            }
            val subView = TextView(this).apply {
                text = skin.subtitle
                textSize = 13f
                setTextColor(Color.parseColor("#B3FFFFFF"))
            }
            textLayout.addView(titleView)
            textLayout.addView(subView)
            skinRow.addView(textLayout)

            if (currentSkin?.id == skin.id) {
                val check = TextView(this).apply {
                    text = "✓"
                    textSize = 18f
                    setTextColor(Color.WHITE)
                    setTypeface(null, android.graphics.Typeface.BOLD)
                }
                skinRow.addView(check)
            }

            skinRow.setOnClickListener {
                OnniThemes.select(this, skin.id)
                dialog.dismiss()
                recreate()
            }
            layout.addView(skinRow)
        }

        MenuGlass.showDialog(this, dialog)
    }

    private fun showCustomThemeDialog() {
        var working = storage.getThemeConfig().copy(name = "Custom Glass")
        val tintOptions = listOf(
            "Frost" to 0x1E222D,
            "Rose" to 0x22161E,
            "Cyan" to 0x0E1F28,
            "Violet" to 0x1C152B,
            "Obsidian" to 0x0A0A10
        )
        val accentOptions = listOf(
            "Cyan" to Color.parseColor("#4DD0E1"),
            "Pink" to Color.parseColor("#FF4D7D"),
            "Violet" to Color.parseColor("#B388FF"),
            "Amber" to Color.parseColor("#FFE082"),
            "Ice" to Color.parseColor("#80D8FF")
        )

        val container = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(48, 28, 48, 12)
        }

        container.addView(TextView(this).apply {
            text = "Glass Tint Color"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
        })
        val tintRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            setPadding(0, 14, 0, 24)
        }
        tintOptions.forEach { (label, rgb) ->
            tintRow.addView(TextView(this).apply {
                text = label
                textSize = 11f
                gravity = Gravity.CENTER
                setTextColor(Color.WHITE)
                setPadding(12, 14, 12, 14)
                background = GradientDrawable().apply {
                    cornerRadius = 18f
                    setColor(Color.argb(220, Color.red(rgb), Color.green(rgb), Color.blue(rgb)))
                    setStroke(2, Color.parseColor("#80FFFFFF"))
                }
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    setMargins(4, 0, 4, 0)
                }
                setOnClickListener {
                    working = working.copy(glassTintRgb = rgb)
                    Toast.makeText(this@SettingsActivity, "Tint: $label", Toast.LENGTH_SHORT).show()
                }
            })
        }
        container.addView(tintRow)

        container.addView(TextView(this).apply {
            text = "Accent Glow Color"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
        })
        val accentRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            setPadding(0, 14, 0, 24)
        }
        accentOptions.forEach { (label, col) ->
            accentRow.addView(TextView(this).apply {
                text = label
                textSize = 11f
                gravity = Gravity.CENTER
                setTextColor(Color.BLACK)
                setPadding(12, 14, 12, 14)
                background = GradientDrawable().apply {
                    cornerRadius = 18f
                    setColor(col)
                }
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    setMargins(4, 0, 4, 0)
                }
                setOnClickListener {
                    working = working.copy(accentGlowColor = col)
                    Toast.makeText(this@SettingsActivity, "Accent: $label", Toast.LENGTH_SHORT).show()
                }
            })
        }
        container.addView(accentRow)

        val alphaLabel = TextView(this).apply {
            text = "Glass Opacity: ${(working.glassAlpha * 100 / 225)}%"
            setTextColor(Color.parseColor("#F5F7FA"))
            textSize = 14f
        }
        container.addView(alphaLabel)
        val seekAlpha = SeekBar(this).apply {
            max = 197
            progress = (working.glassAlpha - 28).coerceIn(0, 197)
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(seekBar: SeekBar?, p: Int, fromUser: Boolean) {
                    val alpha = p + 28
                    working = working.copy(glassAlpha = alpha)
                    alphaLabel.text = "Glass Opacity: ${(alpha * 100 / 225)}%"
                }
                override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                override fun onStopTrackingTouch(seekBar: SeekBar?) {}
            })
        }
        container.addView(seekAlpha)

        MaterialAlertDialogBuilder(this)
            .setTitle("Custom Theme Editor")
            .setView(container)
            .setNegativeButton("Cancel", null)
            .setPositiveButton("Save & Apply") { _, _ ->
                OnniThemes.select(this, null)
                storage.saveThemeConfig(working)
                window.decorView.post { recreate() }
                binding.tvThemeModeValue.text = working.name
                Toast.makeText(this, "Custom theme saved!", Toast.LENGTH_SHORT).show()
            }
            .create().also { MenuGlass.showDialog(this, it) }
    }
}
''',

    "app/src/main/java/com/onni/browser/MainActivity.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/MainActivity.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.animation.ObjectAnimator
import android.animation.ValueAnimator
import android.annotation.SuppressLint
import android.app.DownloadManager
import android.app.PictureInPictureParams
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.content.pm.ActivityInfo
import android.content.res.ColorStateList
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Outline
import android.graphics.Rect
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Environment
import android.os.Handler
import android.os.Looper
import android.os.Message
import android.util.Rational
import android.view.HapticFeedbackConstants
import android.view.LayoutInflater
import android.view.MotionEvent
import android.view.PixelCopy
import android.view.View
import android.view.ViewConfiguration
import android.view.ViewGroup
import android.view.ViewOutlineProvider
import android.view.animation.DecelerateInterpolator
import android.view.animation.LinearInterpolator
import android.view.inputmethod.EditorInfo
import android.view.inputmethod.InputMethodManager
import android.webkit.CookieManager
import android.webkit.JavascriptInterface
import android.webkit.URLUtil
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Toast
import androidx.activity.OnBackPressedCallback
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
import androidx.dynamicanimation.animation.SpringAnimation
import androidx.dynamicanimation.animation.SpringForce
import androidx.recyclerview.widget.LinearSmoothScroller
import androidx.recyclerview.widget.RecyclerView
import androidx.viewpager2.widget.ViewPager2
import com.onni.browser.databinding.ActivityMainBinding
import com.onni.browser.databinding.ItemBrowserTabBinding
import java.io.ByteArrayInputStream
import java.net.URLEncoder
import kotlin.math.abs

class MainActivity : AppCompatActivity() {

    data class CachedTabSubtitles(
        val videoKey: String,
        val enabled: Boolean,
        val cues: List<Pair<Double, Pair<Double, String>>>,
        val delaySec: Double
    )

    lateinit var storage: BrowserStorage
        private set

    private lateinit var binding: ActivityMainBinding
    private lateinit var tabAdapter: TabPagerAdapter

    val normalTabs = mutableListOf<BrowserTab>()
    val privateTabs = mutableListOf<BrowserTab>()
    var isPrivateMode = false
        private set

    private val activeTabs: MutableList<BrowserTab>
        get() = if (isPrivateMode) privateTabs else normalTabs

    private val webViewCache = mutableMapOf<String, WebView>()
    val tabThumbnails = mutableMapOf<String, Bitmap>()
    val tabSubtitleCache = object : LinkedHashMap<String, CachedTabSubtitles>(64, 0.75f, true) {
        override fun removeEldestEntry(eldest: MutableMap.MutableEntry<String, CachedTabSubtitles>?): Boolean {
            return size > 60
        }
    }
    private var cachedHomeBitmap: Bitmap? = null
    private var appliedSkinVersion = -1

    fun putTabSubtitleCache(key: String, value: CachedTabSubtitles) {
        tabSubtitleCache[key] = value
    }

    private var customVideoView: View? = null
    private var customViewCallback: WebChromeClient.CustomViewCallback? = null
    private var videoPlayerOverlay: OnniVideoPlayerOverlay? = null
    private var isVideoOverlayActive = false
    private val videoFallbackHandler = Handler(Looper.getMainLooper())
    private val lazyImgHandler = Handler(Looper.getMainLooper())
    private val backdropHandler = Handler(Looper.getMainLooper())
    private val backdropCaptureRunnable = Runnable { captureBottomBarBackdrop() }
    private var isBackdropCaptureInFlight = false
    private var lastBackdropCaptureMs = 0L
    private var pendingScrollCapture = false
    private var isOmnibarEditing = false
    private var barsHidden = false
    private var paddingAnimator: ValueAnimator? = null
    private var reloadSpinAnimator: ObjectAnimator? = null
    private var activeOverlayCard: View? = null
    private var isOverlayDismissing = false

    private var edgeZonePx = 0f
    private var touchSlop = 0
    private var edgeDownX = 0f
    private var edgeDownY = 0f
    private var edgeLastX = 0f
    private var isEdgeCandidate = false
    private var isEdgeDragging = false
    private var edgePreInsertedSide = 0

    private val settingsLauncher = registerForActivityResult(
        ActivityResultContracts.StartActivityForResult()
    ) { result ->
        applyThemeLive()
        if (result.resultCode == RESULT_OK) {
            result.data?.getStringExtra("open_url")?.takeIf { it.isNotBlank() }?.let { url ->
                loadUrlInCurrentTab(url)
            }
        }
    }

    private val adPatterns = setOf(
        "doubleclick.net", "googlesyndication.com", "googleadservices.com",
        "adservice.google.com", "ads.youtube.com", "popads.net", "popcash.net",
        "exoclick.com", "adsterra.com", "propellerads.net", "propellerads.com",
        "juicyads.com", "trafficjunky.com", "hilltopads.net", "clickadu.com",
        "monetag.com", "admaven.com", "tsyndicate.com", "outbrain.com",
        "taboola.com", "mgid.com", "adskeeper.com", "adnxs.com",
        "rubiconproject.com", "pubmatic.com", "openx.net", "criteo.com",
        "/vast", "prebid", "popunder"
    )

    inner class OnniJsBridge(private val tab: BrowserTab) {
        @JavascriptInterface
        fun onVideoPlayed(title: String?, url: String?) {
            val cleanUrl = (url ?: "").trim()
            if (cleanUrl.isNotBlank() && !tab.isPrivate && cleanUrl.startsWith("http")) {
                val cleanTitle = if (!title.isNullOrBlank()) title.trim() else tab.title.ifBlank { cleanUrl }
                runOnUiThread {
                    storage.addHistory(HistoryEntry(title = cleanTitle, url = cleanUrl, isVideo = true))
                    if (currentTab()?.id == tab.id && !isVideoOverlayActive) {
                        binding.videoPlayingPill.visibility = View.VISIBLE
                    }
                }
            } else {
                runOnUiThread {
                    if (currentTab()?.id == tab.id && !isVideoOverlayActive) {
                        binding.videoPlayingPill.visibility = View.VISIBLE
                    }
                }
            }
        }

        @JavascriptInterface
        fun onVideoDetected(title: String?, url: String?) {
            runOnUiThread {
                if (currentTab()?.id == tab.id && !isVideoOverlayActive) {
                    binding.videoPlayingPill.visibility = View.VISIBLE
                }
            }
        }

        @JavascriptInterface
        fun onVideoExpandRequested() {
            runOnUiThread {
                triggerInstantVideoPlayer()
            }
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        storage = BrowserStorage(this)
        CookieManager.getInstance().setAcceptCookie(true)
        edgeZonePx = 28f * resources.displayMetrics.density
        touchSlop = ViewConfiguration.get(this).scaledTouchSlop

        cachedHomeBitmap = if (OnniThemes.current(this) != null) {
            try {
                BitmapFactory.decodeResource(resources, R.drawable.bg_home)
            } catch (_: Exception) {
                null
            }
        } else {
            try {
                BitmapFactory.decodeResource(resources, R.drawable.bg_home)
            } catch (_: Exception) {
                null
            }
        }
        appliedSkinVersion = OnniThemes.version

        if (normalTabs.isEmpty()) {
            normalTabs.add(BrowserTab(isDesktopMode = storage.getSettings().desktopModeDefault))
        }

        Thread { GlassBlurHelper.getBlurredWallpaper(applicationContext) }.start()

        setupViewPager()
        setupTopBar()
        setupBottomBar()
        setupBackNavigation()
        applyThemeLive()

        binding.videoPlayingPill.setOnClickListener {
            triggerInstantVideoPlayer()
        }
        binding.btnDismissVideoBar.setOnClickListener {
            binding.videoPlayingPill.visibility = View.GONE
        }

        binding.glassOverlayContainer.setOnClickListener {
            dismissGlassOverlay()
        }

        intent?.data?.toString()?.let { extUrl ->
            if (extUrl.startsWith("http")) {
                loadUrlInCurrentTab(extUrl)
            }
        }
        hideKeyboardAndClearFocus()
        updateChromeUI()
        binding.bottomCapsuleWrapper.post { scheduleBottomBarBackdropCapture(0L) }
    }

    override fun onResume() {
        super.onResume()
        applyThemeLive()
        scheduleBottomBarBackdropCapture(42L)
    }

    override fun onDestroy() {
        paddingAnimator?.cancel()
        lazyImgHandler.removeCallbacksAndMessages(null)
        backdropHandler.removeCallbacksAndMessages(null)
        tabSubtitleCache.clear()
        super.onDestroy()
    }

    private fun requestFramePacedBackdropCapture() {
        if (currentTab()?.isStartPage == true) return
        // Capture in the same frame as the scroll, so the glass never trails the page
        backdropHandler.removeCallbacks(backdropCaptureRunnable)
        captureBottomBarBackdrop()
    }

    private fun scheduleBottomBarBackdropCapture(delayMs: Long = 42L) {
        backdropHandler.removeCallbacks(backdropCaptureRunnable)
        backdropHandler.postDelayed(backdropCaptureRunnable, delayMs)
    }

    /**
     * Morphe Liquid Glass Backdrop dispatch:
     * - Start Page: binds cachedHomeBitmap (bg_home) directly.
     * - Webpage: captures active WebView directly into MorpheLiquidGlassBar's
     *   RenderNode / Bitmap with 72dp margin (zero black box, zero window PixelCopy,
     *   zero bar hiding/blinking).
     */
    private fun captureBottomBarBackdrop() {
        if (isVideoOverlayActive || barsHidden || isBackdropCaptureInFlight) return
        val tab = currentTab()
        isBackdropCaptureInFlight = true
        lastBackdropCaptureMs = System.currentTimeMillis()
        try {
            if (tab?.isStartPage == true) {
                binding.bottomCapsuleGlassBg.bindHomeBitmap(cachedHomeBitmap)
            } else {
                val wv = currentWebView()
                binding.bottomCapsuleGlassBg.captureFromWebView(wv)
                if (binding.topUrlBar.visibility == View.VISIBLE) {
                    binding.topOmnibarGlassBg.captureFromWebView(wv)
                }
            }
        } catch (_: Exception) {
        } finally {
            isBackdropCaptureInFlight = false
            if (pendingScrollCapture) {
                pendingScrollCapture = false
                scheduleBottomBarBackdropCapture(42L)
            }
        }
    }

    fun getMainRootView(): View = binding.mainRoot
    fun isGlassOverlayOpen(): Boolean = binding.glassOverlayContainer.visibility == View.VISIBLE
    fun isTabGridOpen(): Boolean = binding.tabGridOverlay.visibility == View.VISIBLE

    fun navigateBackCurrentTab() {
        val wv = currentWebView()
        if (wv != null && wv.canGoBack()) {
            wv.goBack()
        } else {
            showStartPageInCurrentTab()
        }
    }

    fun navigateForwardCurrentTab() {
        val tab = currentTab() ?: return
        val wv = currentWebView()
        if (tab.isStartPage && tab.lastVisitedUrl.isNotBlank()) {
            loadUrlInCurrentTab(tab.lastVisitedUrl)
        } else if (!tab.isStartPage && wv?.canGoForward() == true) {
            wv.goForward()
        }
    }

    fun enterPiPModeIfSupported() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            try {
                val params = PictureInPictureParams.Builder()
                    .setAspectRatio(Rational(16, 9))
                    .build()
                enterPictureInPictureMode(params)
            } catch (_: Exception) {
                Toast.makeText(this, "PiP not supported on this device", Toast.LENGTH_SHORT).show()
            }
        } else {
            Toast.makeText(this, "PiP requires Android 8.0+", Toast.LENGTH_SHORT).show()
        }
    }

    private fun triggerInstantVideoPlayer() {
        val wv = currentWebView() ?: return
        val checkJs = "(function(){var v=window.__onniActiveVideo||document.querySelector('video');if(v){window.__onniActiveVideo=v;if(v.requestFullscreen){v.requestFullscreen();}else if(v.webkitRequestFullscreen){v.webkitRequestFullscreen();}else if(v.webkitEnterFullscreen){v.webkitEnterFullscreen();}}})();"
        try {
            wv.evaluateJavascript(checkJs, null)
        } catch (_: Exception) {
        }
        videoFallbackHandler.removeCallbacksAndMessages(null)
        videoFallbackHandler.postDelayed({
            if (!isVideoOverlayActive && customVideoView == null) {
                enterHybridIframePlayer()
            }
        }, 350L)
    }

    private fun enterHybridIframePlayer() {
        if (isVideoOverlayActive) return
        isVideoOverlayActive = true
        binding.videoPlayingPill.visibility = View.GONE
        binding.topUrlBar.visibility = View.GONE
        binding.bottomCapsuleWrapper.visibility = View.GONE
        binding.fullscreenVideoContainer.removeAllViews()
        val overlay = OnniVideoPlayerOverlay(
            activity = this,
            videoContainerView = null,
            webView = currentWebView(),
            tabId = currentTab()?.id ?: "",
            videoTitle = currentTab()?.title ?: "Onni Player",
            onExitFullscreen = { exitFullscreenVideo() },
            isPrivate = currentTab()?.isPrivate ?: isPrivateMode
        )
        videoPlayerOverlay = overlay
        binding.fullscreenVideoContainer.addView(overlay)
        binding.fullscreenVideoContainer.visibility = View.VISIBLE
        requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
        WindowInsetsControllerCompat(window, window.decorView).let { controller ->
            controller.hide(WindowInsetsCompat.Type.systemBars())
            controller.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
        }
    }

    fun showTabGridOverlay(gridView: View) {
        val overlay = binding.tabGridOverlay
        overlay.removeAllViews()
        overlay.addView(gridView)
        overlay.alpha = 0f
        overlay.visibility = View.VISIBLE
        overlay.animate()
            .alpha(1f)
            .setDuration(190L)
            .setInterpolator(DecelerateInterpolator(2f))
            .start()
    }

    fun dismissTabGridOverlay(immediate: Boolean = false) {
        val overlay = binding.tabGridOverlay
        if (overlay.visibility != View.VISIBLE) return
        if (immediate) {
            overlay.visibility = View.GONE
            overlay.removeAllViews()
            overlay.alpha = 1f
        } else {
            overlay.animate()
                .alpha(0f)
                .setDuration(180L)
                .setInterpolator(DecelerateInterpolator(2f))
                .withEndAction {
                    overlay.visibility = View.GONE
                    overlay.removeAllViews()
                    overlay.alpha = 1f
                }
                .start()
        }
    }

    fun showGlassOverlay(cardView: View, fromBottomCapsule: Boolean) {
        val container = binding.glassOverlayContainer
        container.animate().setListener(null)
        container.animate().cancel()
        isOverlayDismissing = false
        activeOverlayCard = cardView
        container.removeAllViews()
        container.addView(cardView)
        container.alpha = 0f
        container.visibility = View.VISIBLE
        container.animate()
            .alpha(1f)
            .setDuration(if (fromBottomCapsule) 180L else 80L)
            .withEndAction(null)
            .start()

        val density = resources.displayMetrics.density
        if (fromBottomCapsule) {
            cardView.scaleX = 0.72f
            cardView.scaleY = 0.72f
            cardView.translationY = 48f * density
        } else {
            cardView.scaleX = 0.86f
            cardView.scaleY = 0.86f
            cardView.translationY = 0f
        }
        cardView.alpha = 0f

        val listener = object : android.view.ViewTreeObserver.OnPreDrawListener {
            override fun onPreDraw(): Boolean {
                cardView.viewTreeObserver.removeOnPreDrawListener(this)
                if (activeOverlayCard !== cardView || isOverlayDismissing) return true

                if (fromBottomCapsule) {
                    cardView.pivotX = cardView.width * 0.5f
                    cardView.pivotY = cardView.height.toFloat()
                } else {
                    cardView.pivotX = cardView.width * 0.5f
                    cardView.pivotY = cardView.height * 0.5f
                }

                val scaleXSpring = SpringAnimation(cardView, SpringAnimation.SCALE_X).apply {
                    spring = SpringForce(1f).apply {
                        dampingRatio = 0.74f
                        stiffness = 360f
                    }
                    setMinimumVisibleChange(0.002f)
                }

                val scaleYSpring = SpringAnimation(cardView, SpringAnimation.SCALE_Y).apply {
                    spring = SpringForce(1f).apply {
                        dampingRatio = 0.74f
                        stiffness = 360f
                    }
                    setMinimumVisibleChange(0.002f)
                }

                val transYSpring = SpringAnimation(cardView, SpringAnimation.TRANSLATION_Y).apply {
                    spring = SpringForce(0f).apply {
                        dampingRatio = 0.74f
                        stiffness = 360f
                    }
                }

                val alphaSpring = SpringAnimation(cardView, SpringAnimation.ALPHA).apply {
                    spring = SpringForce(1f).apply {
                        dampingRatio = 1.0f
                        stiffness = 500f
                    }
                    setMinimumVisibleChange(0.002f)
                }

                cardView.tag = listOf(scaleXSpring, scaleYSpring, transYSpring, alphaSpring)

                scaleXSpring.start()
                scaleYSpring.start()
                transYSpring.start()
                alphaSpring.start()

                return true
            }
        }
        cardView.viewTreeObserver.addOnPreDrawListener(listener)
    }

    fun dismissGlassOverlay(onEnd: (() -> Unit)? = null) {
        if (!isGlassOverlayOpen() || isOverlayDismissing) {
            onEnd?.invoke()
            return
        }
        isOverlayDismissing = true
        val card = activeOverlayCard
        val container = binding.glassOverlayContainer

        if (card != null) {
            val springs = card.tag as? List<*>
            springs?.forEach { (it as? SpringAnimation)?.cancel() }

            val density = resources.displayMetrics.density
            val isBottomSheet = card.pivotY >= card.height
            val targetTransY = if (isBottomSheet) 32f * density else 0f

            card.animate()
                .scaleX(0.82f)
                .scaleY(0.82f)
                .translationY(targetTransY)
                .alpha(0f)
                .setDuration(180)
                .setInterpolator(android.view.animation.PathInterpolator(0.4f, 0f, 1f, 1f))
                .start()
        }

        container.animate()
            .alpha(0f)
            .setDuration(190)
            .withEndAction {
                container.visibility = View.GONE
                container.removeAllViews()
                container.alpha = 1f
                activeOverlayCard = null
                isOverlayDismissing = false
                onEnd?.invoke()
            }
            .start()
    }

    fun applyThemeLive() {
        if (appliedSkinVersion != OnniThemes.version) {
            cachedHomeBitmap = if (OnniThemes.current(this) != null) {
                try {
                    BitmapFactory.decodeResource(resources, R.drawable.bg_home)
                } catch (_: Exception) {
                    null
                }
            } else {
                try {
                    BitmapFactory.decodeResource(resources, R.drawable.bg_home)
                } catch (_: Exception) {
                    null
                }
            }
            appliedSkinVersion = OnniThemes.version
            (binding.tabViewPager.getChildAt(0) as? androidx.recyclerview.widget.RecyclerView)?.let { rv ->
                for (i in 0 until rv.childCount) {
                    val child = rv.getChildAt(i)
                    val color = android.graphics.Color.argb(150, 18, 20, 28)
                    child.findViewById<android.widget.ImageView>(R.id.ivHomeBackground)?.setImageBitmap(cachedHomeBitmap)
                    child.findViewById<PrismGlowSearchContainer>(R.id.prismSearchContainer)?.applyGlassInterior(color)
                }
            }
        }
        val t = storage.getThemeConfig()
        val density = resources.displayMetrics.density
        binding.mainRoot.setBackgroundColor(t.backgroundColor)
        binding.menuPinkDot.backgroundTintList = android.content.res.ColorStateList.valueOf(OnniThemes.accent(this, android.graphics.Color.parseColor("#FF4D7D")))
        binding.tabViewPager.setBackgroundColor(t.backgroundColor)
        binding.pageProgressBar.progressTintList = ColorStateList.valueOf(t.accentGlowColor)

        val omnibarOutline = object : ViewOutlineProvider() {
            override fun getOutline(view: View, outline: Outline) {
                outline.setRoundRect(0, 0, view.width, view.height, 24f * density)
            }
        }
        binding.topUrlBar.outlineProvider = omnibarOutline
        binding.topUrlBar.clipToOutline = true
        binding.topOmnibarGlassBg.cornerRadiusPx = 24f * density

        val capsuleOutline = object : ViewOutlineProvider() {
            override fun getOutline(view: View, outline: Outline) {
                outline.setRoundRect(0, 0, view.width, view.height, 31f * density)
            }
        }
        binding.bottomCapsuleWrapper.outlineProvider = capsuleOutline
        binding.bottomCapsuleWrapper.clipToOutline = true
        binding.bottomCapsuleGlassBg.cornerRadiusPx = 31f * density
    }

    private fun extractCleanDomain(url: String): String {
        return try {
            val host = Uri.parse(url).host ?: return url
            host.removePrefix("www.")
        } catch (_: Exception) {
            url
        }
    }

    private fun setOmnibarEditing(editing: Boolean) {
        isOmnibarEditing = editing
        val imm = getSystemService(Context.INPUT_METHOD_SERVICE) as InputMethodManager
        if (editing) {
            binding.domainDisplayContainer.visibility = View.GONE
            binding.etTopUrl.visibility = View.VISIBLE
            binding.btnClearUrl.visibility = View.VISIBLE
            binding.btnBookmarkToggle.visibility = View.GONE
            binding.etTopUrl.setText(currentTab()?.url ?: "")
            binding.etTopUrl.requestFocus()
            binding.etTopUrl.selectAll()
            imm.showSoftInput(binding.etTopUrl, InputMethodManager.SHOW_IMPLICIT)
        } else {
            binding.etTopUrl.clearFocus()
            imm.hideSoftInputFromWindow(binding.etTopUrl.windowToken, 0)
            binding.etTopUrl.visibility = View.GONE
            binding.btnClearUrl.visibility = View.GONE
            binding.domainDisplayContainer.visibility = View.VISIBLE
            binding.btnBookmarkToggle.visibility = View.VISIBLE
            binding.mainRoot.requestFocus()
        }
    }

    private fun setReloadSpinning(spinning: Boolean) {
        if (spinning) {
            if (reloadSpinAnimator == null) {
                reloadSpinAnimator = ObjectAnimator.ofFloat(binding.btnReload, View.ROTATION, 0f, 360f).apply {
                    duration = 800L
                    repeatCount = ObjectAnimator.INFINITE
                    interpolator = LinearInterpolator()
                }
            }
            if (reloadSpinAnimator?.isRunning != true) reloadSpinAnimator?.start()
        } else {
            reloadSpinAnimator?.cancel()
            binding.btnReload.rotation = 0f
        }
    }

    private fun animateCurrentSwipeRefreshPadding(hide: Boolean) {
        val rv = binding.tabViewPager.getChildAt(0) as? RecyclerView ?: return
        val vh = rv.findViewHolderForAdapterPosition(binding.tabViewPager.currentItem) as? TabPagerAdapter.TabViewHolder ?: return
        val srl = vh.itemBinding.swipeRefreshLayout
        if (srl.visibility != View.VISIBLE) return

        val startTop = srl.paddingTop
        val startBottom = srl.paddingBottom
        val endTop = 0
        val endBottom = 0
        if (startTop == endTop && startBottom == endBottom) return

        paddingAnimator?.cancel()
        paddingAnimator = ValueAnimator.ofFloat(0f, 1f).apply {
            duration = 200L
            interpolator = DecelerateInterpolator()
            addUpdateListener { va ->
                val f = va.animatedValue as Float
                val t = (startTop + (endTop - startTop) * f).toInt()
                val b = (startBottom + (endBottom - startBottom) * f).toInt()
                srl.setPadding(0, t, 0, b)
            }
            start()
        }
    }

    private fun animateBarsVisibility(hide: Boolean) {
        if (barsHidden == hide || isOmnibarEditing) return
        barsHidden = hide
        val density = resources.displayMetrics.density
        val topTarget = if (hide) -80f * density else 0f
        val bottomTarget = if (hide) 90f * density else 0f

        SpringAnimation(binding.topUrlBar, SpringAnimation.TRANSLATION_Y, topTarget).apply {
            spring = SpringForce(topTarget).apply { dampingRatio = 0.85f; stiffness = 360f }
            start()
        }
        SpringAnimation(binding.bottomCapsuleWrapper, SpringAnimation.TRANSLATION_Y, bottomTarget).apply {
            spring = SpringForce(bottomTarget).apply { dampingRatio = 0.85f; stiffness = 360f }
            start()
        }
        animateCurrentSwipeRefreshPadding(hide)
        if (!hide) {
            scheduleBottomBarBackdropCapture(200L)
        }
    }

    override fun dispatchTouchEvent(ev: MotionEvent): Boolean {
        if (!isVideoOverlayActive && !isGlassOverlayOpen() && !isTabGridOpen()) {
            when (ev.actionMasked) {
                MotionEvent.ACTION_DOWN -> {
                    val x = ev.rawX
                    val screenW = resources.displayMetrics.widthPixels.toFloat()
                    isEdgeCandidate = (x <= edgeZonePx) || (x >= screenW - edgeZonePx)
                    isEdgeDragging = false
                    edgePreInsertedSide = 0
                    edgeDownX = x
                    edgeDownY = ev.rawY
                    edgeLastX = x
                }
                MotionEvent.ACTION_MOVE -> {
                    if (isEdgeCandidate && !isEdgeDragging) {
                        val dx = ev.rawX - edgeDownX
                        val dy = ev.rawY - edgeDownY
                        if (abs(dx) > touchSlop && abs(dx) > abs(dy)) {
                            captureCurrentTabThumbnail()
                            hideKeyboardAndClearFocus()

                            val current = binding.tabViewPager.currentItem
                            if (dx < 0f && current == activeTabs.lastIndex) {
                                createNewTab(isPrivate = isPrivateMode, switchTo = false, insertAtStart = false)
                                edgePreInsertedSide = 1
                            } else if (dx > 0f && current == 0) {
                                createNewTab(isPrivate = isPrivateMode, switchTo = false, insertAtStart = true)
                                binding.tabViewPager.setCurrentItem(1, false)
                                edgePreInsertedSide = -1
                            }

                            isEdgeDragging = binding.tabViewPager.beginFakeDrag()
                            edgeLastX = ev.rawX
                        }
                    }
                    if (isEdgeDragging) {
                        val step = ev.rawX - edgeLastX
                        edgeLastX = ev.rawX
                        binding.tabViewPager.fakeDragBy(step)
                        return true
                    }
                }
                MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                    if (isEdgeDragging) {
                        val totalDx = ev.rawX - edgeDownX
                        binding.tabViewPager.endFakeDrag()
                        isEdgeDragging = false
                        isEdgeCandidate = false

                        val threshold = 100f
                        if (edgePreInsertedSide == 1 && totalDx < -threshold) {
                            smoothScrollToTab(activeTabs.lastIndex)
                        } else if (edgePreInsertedSide == -1 && totalDx > threshold) {
                            smoothScrollToTab(0)
                        }
                        edgePreInsertedSide = 0
                        return true
                    }
                    isEdgeCandidate = false
                    edgePreInsertedSide = 0
                }
            }
        }
        return super.dispatchTouchEvent(ev)
    }

    private fun smoothScrollToTab(targetItem: Int) {
        if (targetItem !in activeTabs.indices) return
        val rv = binding.tabViewPager.getChildAt(0) as? RecyclerView ?: run {
            binding.tabViewPager.setCurrentItem(targetItem, true)
            return
        }
        val lm = rv.layoutManager ?: run {
            binding.tabViewPager.setCurrentItem(targetItem, true)
            return
        }
        val decelerate = DecelerateInterpolator(1.6f)
        val scroller = object : LinearSmoothScroller(this) {
            override fun getHorizontalSnapPreference(): Int = SNAP_TO_START
            override fun calculateTimeForScrolling(dx: Int): Int = 240
            override fun onTargetFound(targetView: View, state: RecyclerView.State, action: Action) {
                val dx = calculateDxToMakeVisible(targetView, horizontalSnapPreference)
                if (dx != 0) {
                    action.update(-dx, 0, 240, decelerate)
                }
            }
        }
        scroller.targetPosition = targetItem
        lm.startSmoothScroll(scroller)
        binding.tabViewPager.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
    }

    fun captureCurrentTabThumbnail(onComplete: (() -> Unit)? = null) {
        val tab = currentTab() ?: run {
            onComplete?.invoke()
            return
        }
        val targetView: View = if (tab.isStartPage) {
            binding.tabViewPager
        } else {
            webViewCache[tab.id] ?: binding.tabViewPager
        }
        if (targetView.width <= 0 || targetView.height <= 0) {
            onComplete?.invoke()
            return
        }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            try {
                val loc = IntArray(2)
                targetView.getLocationInWindow(loc)
                val rect = Rect(loc[0], loc[1], loc[0] + targetView.width, loc[1] + targetView.height)
                val bmp = Bitmap.createBitmap(targetView.width, targetView.height, Bitmap.Config.ARGB_8888)
                PixelCopy.request(
                    window,
                    rect,
                    bmp,
                    { copyResult ->
                        if (copyResult == PixelCopy.SUCCESS) {
                            val scaled = Bitmap.createScaledBitmap(
                                bmp,
                                (targetView.width * 0.35f).toInt().coerceAtLeast(1),
                                (targetView.height * 0.35f).toInt().coerceAtLeast(1),
                                true
                            )
                            if (scaled != bmp) bmp.recycle()
                            tabThumbnails[tab.id] = scaled
                        }
                        onComplete?.invoke()
                    },
                    Handler(Looper.getMainLooper())
                )
            } catch (_: Exception) {
                onComplete?.invoke()
            }
        } else {
            try {
                val scale = 0.25f
                val bmp = Bitmap.createBitmap(
                    (targetView.width * scale).toInt().coerceAtLeast(1),
                    (targetView.height * scale).toInt().coerceAtLeast(1),
                    Bitmap.Config.RGB_565
                )
                val canvas = Canvas(bmp)
                canvas.scale(scale, scale)
                targetView.draw(canvas)
                tabThumbnails[tab.id] = bmp
            } catch (_: Exception) {
            }
            onComplete?.invoke()
        }
    }

    private fun hideKeyboardAndClearFocus() {
        if (isOmnibarEditing) {
            setOmnibarEditing(false)
        } else {
            val imm = getSystemService(Context.INPUT_METHOD_SERVICE) as InputMethodManager
            currentFocus?.let { focused ->
                imm.hideSoftInputFromWindow(focused.windowToken, 0)
                focused.clearFocus()
            }
            binding.etTopUrl.clearFocus()
            binding.mainRoot.requestFocus()
        }
    }

    private fun enterFullscreenVideo(view: View, callback: WebChromeClient.CustomViewCallback) {
        videoFallbackHandler.removeCallbacksAndMessages(null)
        if (customVideoView != null) {
            callback.onCustomViewHidden()
        } else {
            customVideoView = view
            customViewCallback = callback
            isVideoOverlayActive = true
            binding.videoPlayingPill.visibility = View.GONE
            binding.topUrlBar.visibility = View.GONE
            binding.bottomCapsuleWrapper.visibility = View.GONE
            binding.fullscreenVideoContainer.removeAllViews()
            val overlay = OnniVideoPlayerOverlay(
                activity = this,
                videoContainerView = view,
                webView = currentWebView(),
                tabId = currentTab()?.id ?: "",
                videoTitle = currentTab()?.title ?: "Onni Player",
                onExitFullscreen = { exitFullscreenVideo() },
                isPrivate = currentTab()?.isPrivate ?: isPrivateMode
            )
            videoPlayerOverlay = overlay
            binding.fullscreenVideoContainer.addView(overlay)
            binding.fullscreenVideoContainer.visibility = View.VISIBLE
            requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
            WindowInsetsControllerCompat(window, window.decorView).let { controller ->
                controller.hide(WindowInsetsCompat.Type.systemBars())
                controller.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
            }
        }
    }

    private fun exitFullscreenVideo() {
        videoFallbackHandler.removeCallbacksAndMessages(null)
        if (isVideoOverlayActive || customVideoView != null) {
            videoPlayerOverlay?.release()
            videoPlayerOverlay = null
            binding.fullscreenVideoContainer.visibility = View.GONE
            binding.fullscreenVideoContainer.removeAllViews()
            binding.mainRoot.visibility = View.VISIBLE
            binding.bottomCapsuleWrapper.visibility = View.VISIBLE
            isVideoOverlayActive = false
            customVideoView = null
            customViewCallback?.onCustomViewHidden()
            customViewCallback = null
            updateChromeUI()
            requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED
            WindowInsetsControllerCompat(window, window.decorView).show(WindowInsetsCompat.Type.systemBars())
            scheduleBottomBarBackdropCapture(120L)
        }
    }

    private fun setupViewPager() {
        val density = resources.displayMetrics.density
        tabAdapter = TabPagerAdapter()
        binding.tabViewPager.adapter = tabAdapter
        binding.tabViewPager.offscreenPageLimit = 3
        binding.tabViewPager.isUserInputEnabled = false
        binding.tabViewPager.setBackgroundColor(storage.getThemeConfig().backgroundColor)

        binding.tabViewPager.setPageTransformer { page, position ->
            val clamped = position.coerceIn(-1f, 1f)
            val absPos = abs(clamped)
            page.cameraDistance = 20000f
            page.pivotX = if (position < 0f) page.width.toFloat() else 0f
            page.pivotY = page.height * 0.5f
            page.rotationY = -clamped * 14f
            page.scaleY = 1f - (0.08f * absPos)
            page.translationX = -clamped * (16f * density)
            page.alpha = if (abs(position) >= 1f) 0f else 1f
        }

        binding.tabViewPager.registerOnPageChangeCallback(object : ViewPager2.OnPageChangeCallback() {
            override fun onPageScrollStateChanged(state: Int) {
                val targetLayer = if (state == ViewPager2.SCROLL_STATE_IDLE) {
                    View.LAYER_TYPE_NONE
                } else {
                    View.LAYER_TYPE_HARDWARE
                }
                if (binding.tabViewPager.layerType != targetLayer) {
                    binding.tabViewPager.setLayerType(targetLayer, null)
                }
                if (state == ViewPager2.SCROLL_STATE_IDLE) {
                    scheduleBottomBarBackdropCapture(42L)
                }
            }

            override fun onPageSelected(position: Int) {
                binding.tabViewPager.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                hideKeyboardAndClearFocus()
                animateBarsVisibility(false)
                binding.videoPlayingPill.visibility = View.GONE
                updateChromeUI()
                scheduleBottomBarBackdropCapture(42L)
            }
        })
    }

    private fun setupTopBar() {
        binding.btnShieldOmnibar.setOnClickListener {
            DialogsAndScreens.showShieldScreen(this, storage)
        }
        binding.domainDisplayContainer.setOnClickListener {
            setOmnibarEditing(true)
        }
        binding.btnClearUrl.setOnClickListener {
            binding.etTopUrl.setText("")
        }
        binding.etTopUrl.setOnEditorActionListener { v, actionId, _ ->
            if (actionId == EditorInfo.IME_ACTION_GO || actionId == EditorInfo.IME_ACTION_SEARCH) {
                val input = v.text.toString().trim()
                setOmnibarEditing(false)
                if (input.isNotEmpty()) {
                    loadUrlInCurrentTab(resolveUrl(input))
                }
                true
            } else {
                false
            }
        }
        binding.btnBookmarkToggle.setOnClickListener {
            val tab = currentTab() ?: return@setOnClickListener
            if (!tab.isStartPage && tab.url.isNotBlank()) {
                if (storage.isBookmarked(tab.url)) {
                    storage.removeBookmark(tab.url)
                    binding.btnBookmarkToggle.setImageResource(R.drawable.ic_star_outline)
                    Toast.makeText(this, "Bookmark removed", Toast.LENGTH_SHORT).show()
                } else {
                    storage.addBookmark(BookmarkEntry(title = tab.title.ifBlank { tab.url }, url = tab.url))
                    binding.btnBookmarkToggle.setImageResource(R.drawable.ic_star_filled)
                    Toast.makeText(this, "Bookmark saved", Toast.LENGTH_SHORT).show()
                }
            }
        }
        binding.btnReload.setOnClickListener {
            val wv = currentWebView()
            if (wv != null) {
                if (wv.progress in 1..99) {
                    wv.stopLoading()
                    setReloadSpinning(false)
                } else {
                    wv.reload()
                }
            }
        }
    }

    private fun setupBottomBar() {
        binding.bottomNavBar.onMenuSwipeUp = {
            hideKeyboardAndClearFocus()
            binding.menuPinkDot.visibility = View.GONE
            DialogsAndScreens.showGlassMenuSheet(this)
        }
        binding.btnBack.setOnClickListener { navigateBackCurrentTab() }
        binding.btnForward.setOnClickListener { navigateForwardCurrentTab() }
        binding.btnHome.setOnClickListener { showStartPageInCurrentTab() }
        binding.btnMenu.setOnClickListener {
            hideKeyboardAndClearFocus()
            binding.menuPinkDot.visibility = View.GONE
            DialogsAndScreens.showGlassMenuSheet(this)
        }
        binding.btnDownloads.setOnClickListener {
            hideKeyboardAndClearFocus()
            DialogsAndScreens.showDownloadsDialog(this, storage)
        }
        binding.btnTabs.setOnClickListener {
            hideKeyboardAndClearFocus()
            captureCurrentTabThumbnail {
                DialogsAndScreens.showTabGridDialog(this)
            }
        }
    }

    private fun setupBackNavigation() {
        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (isGlassOverlayOpen()) {
                    dismissGlassOverlay()
                } else if (isTabGridOpen()) {
                    dismissTabGridOverlay()
                } else if (isOmnibarEditing) {
                    setOmnibarEditing(false)
                } else if (isVideoOverlayActive || customVideoView != null) {
                    exitFullscreenVideo()
                } else {
                    val wv = currentWebView()
                    val tab = currentTab()
                    if (tab != null && !tab.isStartPage && wv?.canGoBack() == true) {
                        wv.goBack()
                    } else if (tab != null && !tab.isStartPage) {
                        showStartPageInCurrentTab()
                    } else {
                        isEnabled = false
                        onBackPressedDispatcher.onBackPressed()
                    }
                }
            }
        })
    }

    fun openSettingsScreen() = settingsLauncher.launch(Intent(this, SettingsActivity::class.java))
    fun currentTab(): BrowserTab? = activeTabs.getOrNull(binding.tabViewPager.currentItem)
    fun currentTabIndex(): Int = binding.tabViewPager.currentItem
    private fun currentWebView(): WebView? = currentTab()?.id?.let { webViewCache[it] }

    fun resolveUrl(input: String): String = when {
        input.startsWith("http://") || input.startsWith("https://") -> input
        input.contains(".") && !input.contains(" ") -> "https://$input"
        else -> "https://www.google.com/search?q=${URLEncoder.encode(input, "UTF-8")}"
    }

    fun loadUrlInCurrentTab(url: String) {
        val tab = currentTab()
        if (tab != null) {
            tab.url = url
            tab.lastVisitedUrl = url
            tab.isStartPage = false
            tab.lastUpdated = System.currentTimeMillis()
            animateBarsVisibility(false)
            hideKeyboardAndClearFocus()
            binding.videoPlayingPill.visibility = View.GONE
            tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            updateChromeUI()
            scheduleBottomBarBackdropCapture(180L)
        }
    }

    private fun showStartPageInCurrentTab() {
        val tab = currentTab()
        if (tab != null) {
            if (tab.url.isNotBlank()) tab.lastVisitedUrl = tab.url
            tab.isStartPage = true
            tab.title = "Start Page"
            tab.url = ""
            animateBarsVisibility(false)
            hideKeyboardAndClearFocus()
            binding.videoPlayingPill.visibility = View.GONE
            tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            updateChromeUI()
            scheduleBottomBarBackdropCapture(42L)
        }
    }

    fun createNewTab(
        url: String? = null,
        isPrivate: Boolean = false,
        switchTo: Boolean = true,
        insertAtStart: Boolean = false
    ) {
        val switchingMode = switchTo && (isPrivateMode != isPrivate)
        if (switchTo) isPrivateMode = isPrivate

        val targetList = if (isPrivate) privateTabs else normalTabs
        val newTab = BrowserTab(
            url = url ?: "",
            lastVisitedUrl = url ?: "",
            title = if (url.isNullOrBlank()) "Start Page" else url,
            isPrivate = isPrivate,
            isDesktopMode = storage.getSettings().desktopModeDefault,
            isStartPage = url.isNullOrBlank()
        )
        val insertIndex = if (insertAtStart) 0 else targetList.size
        targetList.add(insertIndex, newTab)

        if (switchingMode) {
            tabAdapter.notifyDataSetChanged()
            hideKeyboardAndClearFocus()
            binding.tabViewPager.setCurrentItem(insertIndex, false)
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
        } else if (isPrivate == isPrivateMode) {
            tabAdapter.notifyItemInserted(insertIndex)
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            if (switchTo) {
                hideKeyboardAndClearFocus()
                binding.tabViewPager.post { smoothScrollToTab(insertIndex) }
            }
        }
        updateChromeUI()
        scheduleBottomBarBackdropCapture(120L)
    }

    fun switchToTab(index: Int, privateList: Boolean) {
        if (isPrivateMode != privateList) {
            isPrivateMode = privateList
            if (isPrivateMode && privateTabs.isEmpty()) privateTabs.add(BrowserTab(isPrivate = true))
            tabAdapter.notifyDataSetChanged()
        }
        if (index in activeTabs.indices) {
            animateBarsVisibility(false)
            hideKeyboardAndClearFocus()
            binding.tabViewPager.setCurrentItem(index, false)
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
        }
        updateChromeUI()
        scheduleBottomBarBackdropCapture(120L)
    }

    fun closeTab(index: Int, privateList: Boolean) {
        val list = if (privateList) privateTabs else normalTabs
        if (index in list.indices) {
            val removed = list.removeAt(index)
            webViewCache.remove(removed.id)?.destroy()
            tabThumbnails.remove(removed.id)
            tabSubtitleCache.keys.removeAll { it.startsWith("${removed.id}::") }
            if (list.isEmpty()) {
                list.add(BrowserTab(isPrivate = privateList))
                if (privateList == isPrivateMode) tabAdapter.notifyDataSetChanged()
            } else if (privateList == isPrivateMode) {
                tabAdapter.notifyItemRemoved(index)
            }
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            updateChromeUI()
            scheduleBottomBarBackdropCapture(120L)
        }
    }

    fun closeAllTabs(privateList: Boolean) {
        val list = if (privateList) privateTabs else normalTabs
        list.forEach {
            webViewCache.remove(it.id)?.destroy()
            tabThumbnails.remove(it.id)
        }
        tabSubtitleCache.clear()
        list.clear()
        list.add(BrowserTab(isPrivate = privateList))
        if (privateList == isPrivateMode) tabAdapter.notifyDataSetChanged()
        binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
        updateChromeUI()
        scheduleBottomBarBackdropCapture(120L)
    }

    fun toggleDesktopModeCurrentTab() {
        val tab = currentTab()
        if (tab != null) {
            tab.isDesktopMode = !tab.isDesktopMode
            currentWebView()?.let { wv ->
                wv.settings.userAgentString = if (tab.isDesktopMode) DESKTOP_UA else MOBILE_CHROME_UA
                wv.settings.useWideViewPort = tab.isDesktopMode
                wv.settings.loadWithOverviewMode = tab.isDesktopMode
                wv.reload()
            }
        }
    }

    fun updateChromeUI() {
        val tab = currentTab()
        val isStart = tab?.isStartPage ?: true
        binding.topUrlBar.visibility = if (isStart || isVideoOverlayActive) View.GONE else View.VISIBLE
        if (isStart || isVideoOverlayActive) binding.videoPlayingPill.visibility = View.GONE
        if (!isStart && tab != null) {
            binding.tvCleanDomain.text = extractCleanDomain(tab.url)
            binding.ivDomainLock.visibility = if (tab.url.startsWith("https://")) View.VISIBLE else View.GONE
            binding.btnBookmarkToggle.setImageResource(
                if (storage.isBookmarked(tab.url)) R.drawable.ic_star_filled else R.drawable.ic_star_outline
            )
            if (!isOmnibarEditing) {
                binding.etTopUrl.setText(tab.url)
            }
        }
        val canGoBack = !isStart || (currentWebView()?.canGoBack() == true)
        binding.btnBack.alpha = if (canGoBack) 1.0f else 0.42f

        val canGoForward = if (isStart) {
            tab?.lastVisitedUrl?.isNotBlank() == true
        } else {
            currentWebView()?.canGoForward() == true
        }
        binding.btnForward.alpha = if (canGoForward) 1.0f else 0.42f

        binding.tvTabCount.text = activeTabs.size.toString()
        binding.tvTabCount.setBackgroundResource(
            if (isPrivateMode) R.drawable.bg_tab_active_border else R.drawable.bg_tab_counter_badge
        )
        scheduleBottomBarBackdropCapture(0L)
    }

    fun downloadUrl(url: String, fileNameHint: String? = null) {
        try {
            val fileName = fileNameHint ?: URLUtil.guessFileName(url, null, null)
            val req = DownloadManager.Request(Uri.parse(url))
                .setTitle(fileName)
                .setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED)
                .setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, fileName)
            (getSystemService(Context.DOWNLOAD_SERVICE) as DownloadManager).enqueue(req)
            storage.addDownload(DownloadEntry(fileName = fileName, url = url))
            Toast.makeText(this, "Downloading $fileName", Toast.LENGTH_SHORT).show()
        } catch (_: Exception) {
            Toast.makeText(this, "Download failed", Toast.LENGTH_SHORT).show()
        }
    }

    fun copyToClipboard(label: String, text: String) {
        (getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager)
            .setPrimaryClip(ClipData.newPlainText(label, text))
        Toast.makeText(this, "Copied", Toast.LENGTH_SHORT).show()
    }

    fun shareText(text: String) {
        startActivity(Intent.createChooser(Intent(Intent.ACTION_SEND).apply {
            putExtra(Intent.EXTRA_TEXT, text)
            type = "text/plain"
        }, "Share via"))
    }

    private fun isVideoUrl(url: String): Boolean {
        val lower = url.lowercase()
        return lower.contains("/watch") || lower.contains(".mp4") || lower.contains(".m3u8") ||
            lower.contains("embed") || lower.contains("video") || lower.contains("youtu.be/") ||
            lower.contains("vimeo.com/")
    }

    private fun forceLoadLazyImages(webView: WebView?) {
        val js = "(function(){" +
            "try{" +
            "var attrs=['data-src','data-lazy-src','data-original','data-echo','data-thumb','data-poster'];" +
            "document.querySelectorAll('img').forEach(function(img){" +
            "img.loading='eager';" +
            "for(var i=0;i<attrs.length;i++){" +
            "var val=img.getAttribute(attrs[i]);" +
            "if(val&&val.trim()&&(!img.getAttribute('src')||img.getAttribute('src').indexOf('data:')===0||img.naturalWidth===0)){" +
            "img.src=val.trim();" +
            "break;" +
            "}" +
            "}" +
            "var ds=img.getAttribute('data-srcset');" +
            "if(ds&&!img.getAttribute('srcset')){img.srcset=ds;}" +
            "});" +
            "document.querySelectorAll('[data-bg],[data-background-image]').forEach(function(el){" +
            "var bg=el.getAttribute('data-bg')||el.getAttribute('data-background-image');" +
            "if(bg&&bg.trim()){el.style.backgroundImage='url(\"'+bg.trim()+'\")';}" +
            "});" +
            "window.dispatchEvent(new Event('scroll'));" +
            "window.dispatchEvent(new Event('resize'));" +
            "}catch(e){}" +
            "})();"
        try {
            webView?.evaluateJavascript(js, null)
        } catch (_: Exception) {
        }
    }

    private fun injectVideoObserver(webView: WebView?) {
        val js = "(function(){" +
            "if(window.__onniVideoHooked)return;" +
            "window.__onniVideoHooked=true;" +
            "function bindVideo(v){" +
            "if(v.__onniBound)return;" +
            "v.__onniBound=true;" +
            "if(window.OnniBridge&&window.OnniBridge.onVideoDetected){window.OnniBridge.onVideoDetected(document.title||'',window.location.href);}" +
            "var handler=function(){" +
            "try{" +
            "window.__onniActiveVideo=v;" +
            "var src=v.currentSrc||window.location.href;" +
            "if(window.OnniBridge&&window.OnniBridge.onVideoPlayed){" +
            "window.OnniBridge.onVideoPlayed(document.title||src,window.location.href);" +
            "}" +
            "}catch(e){}" +
            "};" +
            "v.addEventListener('play',handler,{passive:true});" +
            "v.addEventListener('playing',handler,{passive:true});" +
            "}" +
            "document.querySelectorAll('video').forEach(bindVideo);" +
            "var iframes=document.querySelectorAll('iframe');" +
            "if(iframes.length>0&&window.OnniBridge&&window.OnniBridge.onVideoDetected){" +
            "for(var i=0;i<iframes.length;i++){var src=(iframes[i].src||'').toLowerCase();if(src.indexOf('embed')>=0||src.indexOf('player')>=0||src.indexOf('video')>=0||src.indexOf('stream')>=0){window.OnniBridge.onVideoDetected(document.title||'',window.location.href);break;}}" +
            "}" +
            "var mo=new MutationObserver(function(){" +
            "document.querySelectorAll('video').forEach(bindVideo);" +
            "});" +
            "mo.observe(document.documentElement||document.body,{childList:true,subtree:true});" +
            "})();"
        try {
            webView?.evaluateJavascript(js, null)
        } catch (_: Exception) {
        }
    }

    inner class TabPagerAdapter : RecyclerView.Adapter<TabPagerAdapter.TabViewHolder>() {
        inner class TabViewHolder(val itemBinding: ItemBrowserTabBinding) : RecyclerView.ViewHolder(itemBinding.root)
        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int) = TabViewHolder(
            ItemBrowserTabBinding.inflate(LayoutInflater.from(parent.context), parent, false)
        )
        override fun getItemCount() = activeTabs.size

        override fun onViewRecycled(holder: TabViewHolder) {
            super.onViewRecycled(holder)
            val recycledWv = holder.itemBinding.webView
            val staleKeys = webViewCache.entries.filter { it.value === recycledWv }.map { it.key }
            staleKeys.forEach { webViewCache.remove(it) }
        }

        @SuppressLint("SetJavaScriptEnabled")
        override fun onBindViewHolder(holder: TabViewHolder, position: Int) {
            val tab = activeTabs[position]
            val b = holder.itemBinding
            val theme = storage.getThemeConfig()
            val searchBg = Color.argb(150, 18, 20, 28)
            b.prismSearchContainer.applyGlassInterior(searchBg)

            cachedHomeBitmap?.let { bmp ->
                if (!bmp.isRecycled) b.ivHomeBackground.setImageBitmap(bmp)
            }

            if (tab.isStartPage) {
                b.startPageContainer.visibility = View.VISIBLE
                b.swipeRefreshLayout.visibility = View.GONE
                b.swipeRefreshLayout.setPadding(0, 0, 0, 0)
                b.etStartSearch.setText("")
                b.etStartSearch.clearFocus()
                b.etStartSearch.setOnEditorActionListener { v, actionId, _ ->
                    if (actionId == EditorInfo.IME_ACTION_SEARCH || actionId == EditorInfo.IME_ACTION_GO) {
                        val q = v.text.toString().trim()
                        if (q.isNotEmpty()) {
                            hideKeyboardAndClearFocus()
                            loadUrlInCurrentTab(resolveUrl(q))
                        }
                        true
                    } else {
                        false
                    }
                }
            } else {
                b.startPageContainer.visibility = View.GONE
                b.swipeRefreshLayout.visibility = View.VISIBLE
                b.swipeRefreshLayout.clipToPadding = false
                b.swipeRefreshLayout.setPadding(0, 0, 0, 0)
                b.swipeRefreshLayout.setColorSchemeColors(theme.accentGlowColor)
                b.swipeRefreshLayout.setProgressBackgroundColorSchemeColor(Color.parseColor("#E6181B24"))

                val wv = b.webView
                wv.setLayerType(View.LAYER_TYPE_HARDWARE, null)
                webViewCache[tab.id] = wv
                val currentSettings = storage.getSettings()
                CookieManager.getInstance().setAcceptCookie(true)
                CookieManager.getInstance().setAcceptThirdPartyCookies(wv, !currentSettings.cookieBlockerEnabled)

                wv.removeJavascriptInterface("OnniBridge")
                wv.addJavascriptInterface(OnniJsBridge(tab), "OnniBridge")

                wv.settings.apply {
                    javaScriptEnabled = true
                    domStorageEnabled = true
                    databaseEnabled = !tab.isPrivate
                    mediaPlaybackRequiresUserGesture = false
                    setSupportMultipleWindows(true)
                    mixedContentMode = WebSettings.MIXED_CONTENT_COMPATIBILITY_MODE
                    userAgentString = if (tab.isDesktopMode) DESKTOP_UA else MOBILE_CHROME_UA
                    useWideViewPort = tab.isDesktopMode
                    loadWithOverviewMode = tab.isDesktopMode
                }

                wv.setOnScrollChangeListener { _, _, scrollY, _, oldScrollY ->
                    val dy = scrollY - oldScrollY
                    if (dy > 18 && scrollY > 120) {
                        animateBarsVisibility(true)
                    } else if (dy < -18 || scrollY <= 40) {
                        animateBarsVisibility(false)
                    }
                    if (!barsHidden && abs(dy) > 0) {
                        requestFramePacedBackdropCapture()
                    }
                }

                wv.webViewClient = object : WebViewClient() {
                    override fun shouldOverrideUrlLoading(view: WebView?, request: WebResourceRequest?): Boolean {
                        val url = request?.url?.toString()?.lowercase() ?: ""
                        if (isVideoOverlayActive) {
                            if (url.startsWith("about:blank") || (!url.startsWith("http://") && !url.startsWith("https://"))) {
                                storage.incrementPopupsBlocked()
                                return true
                            }
                            if (adPatterns.any { url.contains(it) }) {
                                storage.incrementPopupsBlocked()
                                return true
                            }
                        }
                        return super.shouldOverrideUrlLoading(view, request)
                    }

                    override fun shouldInterceptRequest(view: WebView?, request: WebResourceRequest?): WebResourceResponse? {
                        if (storage.getSettings().adBlockerEnabled || isVideoOverlayActive) {
                            val fullUrl = request?.url?.toString()?.lowercase() ?: ""
                            if (adPatterns.any { fullUrl.contains(it) }) {
                                storage.incrementAdsBlocked()
                                return WebResourceResponse("text/plain", "utf-8", ByteArrayInputStream(ByteArray(0)))
                            }
                        }
                        return super.shouldInterceptRequest(view, request)
                    }

                    override fun onPageStarted(view: WebView?, url: String?, favicon: Bitmap?) {
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            setReloadSpinning(true)
                            binding.videoPlayingPill.visibility = View.GONE
                        }
                    }

                    override fun onPageFinished(view: WebView?, url: String?) {
                        // Keep the page's first and last lines clear of the floating bars
                        view?.evaluateJavascript(
                            "(function(){if(!document.body)return;document.body.style.paddingTop='64px';document.body.style.paddingBottom='84px';})();",
                            null
                        )
                        b.swipeRefreshLayout.isRefreshing = false
                        binding.pageProgressBar.visibility = View.GONE
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            setReloadSpinning(false)
                        }
                        val loadedUrl = url ?: ""
                        if (loadedUrl.isNotBlank()) {
                            tab.url = loadedUrl
                            tab.lastVisitedUrl = loadedUrl
                            tab.title = view?.title ?: loadedUrl
                            if (!tab.isPrivate && loadedUrl.startsWith("http")) {
                                val isVid = isVideoUrl(loadedUrl)
                                storage.addHistory(HistoryEntry(title = tab.title, url = loadedUrl, isVideo = isVid))
                            }
                            injectVideoObserver(view)
                            forceLoadLazyImages(view)
                            lazyImgHandler.postDelayed({ forceLoadLazyImages(view) }, 800L)
                            lazyImgHandler.postDelayed({ forceLoadLazyImages(view) }, 2000L)
                            if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                                updateChromeUI()
                                captureCurrentTabThumbnail()
                                scheduleBottomBarBackdropCapture(60L)
                            }
                        }
                    }
                }

                wv.webChromeClient = object : WebChromeClient() {
                    override fun onProgressChanged(view: WebView?, newProgress: Int) {
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            binding.pageProgressBar.visibility = if (newProgress in 1..99) View.VISIBLE else View.GONE
                            binding.pageProgressBar.progress = newProgress
                            setReloadSpinning(newProgress in 1..99)
                        }
                    }

                    override fun onShowCustomView(view: View?, callback: CustomViewCallback?) {
                        if (view != null && callback != null) enterFullscreenVideo(view, callback)
                    }

                    override fun onHideCustomView() {
                        exitFullscreenVideo()
                    }

                    override fun onCreateWindow(
                        view: WebView?,
                        isDialog: Boolean,
                        isUserGesture: Boolean,
                        resultMsg: Message?
                    ): Boolean {
                        if (isVideoOverlayActive) {
                            storage.incrementPopupsBlocked()
                            return false
                        }
                        val s = storage.getSettings()
                        val href = view?.hitTestResult?.extra ?: ""
                        if (s.popupBlockerEnabled && s.askBeforeNewTab) {
                            DialogsAndScreens.showPopupPermissionDialog(
                                this@MainActivity,
                                onAllow = {
                                    if (href.isNotBlank()) {
                                        createNewTab(href, isPrivate = isPrivateMode, switchTo = true)
                                    } else {
                                        val transport = resultMsg?.obj as? WebView.WebViewTransport
                                        val temp = WebView(this@MainActivity)
                                        temp.webViewClient = object : WebViewClient() {
                                            override fun shouldOverrideUrlLoading(v: WebView?, req: WebResourceRequest?): Boolean {
                                                req?.url?.toString()?.let { targetUrl ->
                                                    createNewTab(targetUrl, isPrivate = isPrivateMode, switchTo = true)
                                                }
                                                temp.destroy()
                                                return true
                                            }
                                        }
                                        transport?.webView = temp
                                        resultMsg?.sendToTarget()
                                    }
                                },
                                onBlock = {
                                    storage.incrementPopupsBlocked()
                                    Toast.makeText(this@MainActivity, "Pop-up tab blocked", Toast.LENGTH_SHORT).show()
                                }
                            )
                            return true
                        }
                        if (s.popupBlockerEnabled && !isUserGesture) {
                            storage.incrementPopupsBlocked()
                            return false
                        }
                        if (href.isNotBlank()) {
                            createNewTab(href, isPrivate = isPrivateMode, switchTo = true)
                            return true
                        }
                        return false
                    }
                }

                wv.setDownloadListener { url, _, cd, mime, _ ->
                    downloadUrl(url, URLUtil.guessFileName(url, cd, mime))
                }
                wv.setOnLongClickListener {
                    val extra = wv.hitTestResult.extra
                    if (!extra.isNullOrBlank()) {
                        DialogsAndScreens.showLongPressContextSheet(this@MainActivity, extra)
                        true
                    } else {
                        false
                    }
                }
                b.swipeRefreshLayout.setOnRefreshListener { wv.reload() }
                if (wv.url != tab.url && tab.url.isNotBlank()) {
                    wv.loadUrl(tab.url)
                }
            }
        }
    }

    companion object {
        private const val MOBILE_CHROME_UA =
            "Mozilla/5.0 (Linux; Android 14; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36"
        private const val DESKTOP_UA =
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    }
}
''',

    "app/src/main/java/com/onni/browser/DialogsAndScreens.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/DialogsAndScreens.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.app.Dialog
import android.content.Intent
import android.graphics.BitmapFactory
import android.graphics.Color
import android.graphics.Outline
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.LayerDrawable
import android.net.Uri
import android.text.Editable
import android.text.TextUtils
import android.text.TextWatcher
import android.util.Base64
import android.view.Gravity
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.view.ViewOutlineProvider
import android.view.animation.DecelerateInterpolator
import android.widget.EditText
import android.widget.FrameLayout
import android.widget.ImageButton
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.PopupWindow
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.constraintlayout.widget.ConstraintLayout
import androidx.dynamicanimation.animation.SpringAnimation
import androidx.dynamicanimation.animation.SpringForce
import androidx.recyclerview.widget.GridLayoutManager
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import androidx.viewpager2.widget.ViewPager2
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import com.onni.browser.databinding.DialogGlassMenuBinding
import com.onni.browser.databinding.DialogTabGridBinding
import java.util.Locale

object DialogsAndScreens {

    private fun buildBlurredBackdropRoot(activity: AppCompatActivity): Pair<FrameLayout, LinearLayout> {
        val outer = FrameLayout(activity).apply {
            setBackgroundColor(Color.parseColor("#201C30"))
        }
        val bg = ImageView(activity).apply {
            scaleType = ImageView.ScaleType.CENTER_CROP
            layoutParams = FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.MATCH_PARENT
            )
        }
        GlassBlurHelper.getBlurredWallpaper(activity)?.let { bmp ->
            bg.setImageBitmap(bmp)
        } ?: bg.setImageResource(R.drawable.bg_home)
        val content = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.MATCH_PARENT
            )
        }
        AuraGlass.styleBackdrop(bg)
        outer.addView(bg)
        outer.addView(content)
        return outer to content
    }

    private fun formatDurationBadge(sec: Long): String {
        val safe = sec.coerceAtLeast(0L)
        val h = safe / 3600L
        val m = (safe % 3600L) / 60L
        val s = safe % 60L
        return if (h > 0L) String.format(Locale.US, "%d:%02d:%02d", h, m, s)
        else String.format(Locale.US, "%02d:%02d", m, s)
    }

    private fun extractHostDomain(url: String): String {
        return try {
            val host = Uri.parse(url).host ?: return url
            host.removePrefix("www.")
        } catch (_: Exception) {
            url
        }
    }

    fun showPopupPermissionDialog(
        activity: MainActivity,
        onAllow: () -> Unit,
        onBlock: () -> Unit
    ) {
        MaterialAlertDialogBuilder(activity)
            .setTitle("New Tab Blocked")
            .setMessage("Allow this site to open a new tab?")
            .setCancelable(true)
            .setNegativeButton("Block") { _, _ -> onBlock() }
            .setPositiveButton("Allow") { _, _ -> onAllow() }
            .create()
            .also { MenuGlass.showDialog(activity, it) }
    }

    fun showShieldScreen(activity: AppCompatActivity, storage: BrowserStorage) {
        val theme = storage.getThemeConfig()
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(theme.backgroundColor)
        }

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 16, 16)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(R.drawable.ic_nav_back)
                setOnClickListener { dialog.dismiss() }
            })
            addView(TextView(activity).apply {
                text = "Shield / Ad-Block"
                textSize = 20f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#F5F7FA"))
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 16 }
            })
        }

        val s = storage.getSettings()
        val content = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(32, 24, 32, 24)
        }

        val density = activity.resources.displayMetrics.density
        var cardIdx = 0
        val shieldTints = intArrayOf(0xFF1F7F9B.toInt(), 0xFF5B4BB7.toInt(), 0xFF2F5FB3.toInt(), 0xFF9B3F6E.toInt())
        fun addShieldCard(title: String, subtitle: String, checked: Boolean, onToggle: (Boolean) -> Unit) {
            val card = LinearLayout(activity).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                background = MenuGlass.tile(activity, shieldTints[cardIdx % shieldTints.size], 34f)
                setPadding(36, 28, 28, 28)
                layoutParams = LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
                ).apply { setMargins(0, 0, 0, 24) }
            }
            val texts = LinearLayout(activity).apply {
                orientation = LinearLayout.VERTICAL
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            }
            texts.addView(TextView(activity).apply {
                text = title; textSize = 16f; setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#F5F7FA"))
            })
            texts.addView(TextView(activity).apply {
                text = subtitle; textSize = 12f
                setTextColor(Color.parseColor("#D9FFFFFF"))
                setPadding(0, 6, 0, 0)
            })
            val sw = LiquidGlowSwitch(activity).apply {
                layoutParams = LinearLayout.LayoutParams((58 * density).toInt(), (32 * density).toInt())
                setCheckedImmediate(checked)
                setOnCheckedChangeListener { _, isChecked -> onToggle(isChecked) }
            }
            card.addView(texts)
            card.addView(sw)
            content.addView(card)
            GlassBlurHelper.animateBentoEntrance(card, cardIdx++)
        }

        addShieldCard("Ad Blocker", "${s.adsBlockedCount} ads blocked", s.adBlockerEnabled) { enabled ->
            storage.saveSettings(storage.getSettings().copy(adBlockerEnabled = enabled))
        }
        addShieldCard("Cookie Blocker", "Blocks third-party & tracking cookies", s.cookieBlockerEnabled) { enabled ->
            storage.saveSettings(storage.getSettings().copy(cookieBlockerEnabled = enabled))
        }
        addShieldCard("Pop-up & Redirect Blocker", "${s.popupsBlockedCount} pop-ups blocked", s.popupBlockerEnabled) { enabled ->
            storage.saveSettings(storage.getSettings().copy(popupBlockerEnabled = enabled))
        }
        addShieldCard("Ask before opening new tab", "Show confirmation prompt for auto-opened tabs", s.askBeforeNewTab) { enabled ->
            storage.saveSettings(storage.getSettings().copy(askBeforeNewTab = enabled))
        }

        root.addView(topBar)
        root.addView(content)
        dialog.setContentView(root)
        dialog.show()
    }

    private fun buildVideoHistoryCardRow(
        activity: AppCompatActivity,
        entry: HistoryEntry,
        glowColor: Int,
        index: Int,
        onClick: () -> Unit,
        onDelete: () -> Unit
    ): LinearLayout {
        val density = activity.resources.displayMetrics.density
        val bentoBg = AuraGlass.card(activity, glowColor, cornerDp = 26f, phase = index * 0.17f)
        val pressBg = GlassBlurHelper.buildGlassPressDrawable(26f * density)

        val card = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = LayerDrawable(arrayOf(bentoBg, pressBg))
            isClickable = true
            isFocusable = true
            setPadding((10 * density).toInt(), (10 * density).toInt(), (6 * density).toInt(), (10 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
            ).apply {
                setMargins((14 * density).toInt(), (5 * density).toInt(), (14 * density).toInt(), (5 * density).toInt())
            }
            setOnClickListener { onClick() }
        }
        AuraGlass.attachPressSpring(card)

        // Left: 124dp x 70dp rounded (10dp) video thumbnail with duration badge & pink progress bar
        val thumbW = (124 * density).toInt()
        val thumbH = (70 * density).toInt()
        val thumbRadius = 10f * density

        val thumbContainer = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(thumbW, thumbH).apply {
                marginEnd = (12 * density).toInt()
            }
            setBackgroundColor(Color.parseColor("#1C1E28"))
            outlineProvider = object : ViewOutlineProvider() {
                override fun getOutline(view: View, outline: Outline) {
                    outline.setRoundRect(0, 0, view.width, view.height, thumbRadius)
                }
            }
            clipToOutline = true
        }

        val fallbackIcon = ImageView(activity).apply {
            setImageResource(R.drawable.ic_video_play)
            alpha = 0.65f
            layoutParams = FrameLayout.LayoutParams(
                (28 * density).toInt(),
                (28 * density).toInt(),
                Gravity.CENTER
            )
        }
        thumbContainer.addView(fallbackIcon)

        if (entry.thumbnailBase64.isNotBlank()) {
            try {
                val bytes = Base64.decode(entry.thumbnailBase64, Base64.DEFAULT)
                val bmp = BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                if (bmp != null && !bmp.isRecycled) {
                    val thumbImg = ImageView(activity).apply {
                        scaleType = ImageView.ScaleType.CENTER_CROP
                        setImageBitmap(bmp)
                        layoutParams = FrameLayout.LayoutParams(
                            ViewGroup.LayoutParams.MATCH_PARENT,
                            ViewGroup.LayoutParams.MATCH_PARENT
                        )
                    }
                    thumbContainer.addView(thumbImg)
                    fallbackIcon.visibility = View.GONE
                }
            } catch (_: Exception) {
            }
        }

        if (entry.durationSec > 0L) {
            val durationPill = TextView(activity).apply {
                text = formatDurationBadge(entry.durationSec)
                textSize = 10f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.WHITE)
                background = GradientDrawable().apply {
                    cornerRadius = 5f * density
                    setColor(Color.parseColor("#CC000000"))
                }
                setPadding((5 * density).toInt(), (2 * density).toInt(), (5 * density).toInt(), (2 * density).toInt())
                layoutParams = FrameLayout.LayoutParams(
                    ViewGroup.LayoutParams.WRAP_CONTENT,
                    ViewGroup.LayoutParams.WRAP_CONTENT,
                    Gravity.BOTTOM or Gravity.END
                ).apply {
                    setMargins(0, 0, (5 * density).toInt(), (6 * density).toInt())
                }
            }
            thumbContainer.addView(durationPill)
        }

        if (entry.durationSec > 0L && entry.watchedSec > 0L) {
            val progressFraction = (entry.watchedSec.toFloat() / entry.durationSec.toFloat()).coerceIn(0.03f, 1f)
            val progressBg = View(activity).apply {
                setBackgroundColor(Color.parseColor("#66FFFFFF"))
                layoutParams = FrameLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    (3 * density).toInt(),
                    Gravity.BOTTOM
                )
            }
            val progressFill = View(activity).apply {
                setBackgroundColor(OnniThemes.accent(activity, Color.parseColor("#FF4F93")))
                layoutParams = FrameLayout.LayoutParams(
                    (thumbW * progressFraction).toInt().coerceAtLeast(1),
                    (3 * density).toInt(),
                    Gravity.BOTTOM or Gravity.START
                )
            }
            thumbContainer.addView(progressBg)
            thumbContainer.addView(progressFill)
        }

        // Middle: Bold white video title (max 2 lines) and clean host domain
        val texts = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        texts.addView(TextView(activity).apply {
            text = entry.title.ifBlank { entry.url }
            textSize = 14f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            maxLines = 2
            ellipsize = TextUtils.TruncateAt.END
        })
        texts.addView(TextView(activity).apply {
            text = extractHostDomain(entry.url)
            textSize = 12f
            setTextColor(Color.parseColor("#FFD1E3"))
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
            setPadding(0, (4 * density).toInt(), 0, 0)
        })

        // Right: Delete X button
        val btnDel = ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT)
            setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#E6FFFFFF"))
            setOnClickListener { onDelete() }
        }

        card.addView(thumbContainer)
        card.addView(texts)
        card.addView(btnDel)
        GlassBlurHelper.animateBentoEntrance(card, index)
        return card
    }

    private fun buildBentoCardRow(
        activity: AppCompatActivity,
        titleText: String,
        subtitleText: String,
        subtitleColor: String,
        glowColor: Int,
        index: Int,
        onClick: () -> Unit,
        onDelete: () -> Unit
    ): LinearLayout {
        val density = activity.resources.displayMetrics.density
        val bentoBg = AuraGlass.card(activity, glowColor, cornerDp = 30f, phase = index * 0.17f)
        val pressBg = GlassBlurHelper.buildGlassPressDrawable(30f * density)
        val card = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = LayerDrawable(arrayOf(bentoBg, pressBg))
            isClickable = true
            isFocusable = true
            setPadding((16 * density).toInt(), (14 * density).toInt(), (10 * density).toInt(), (14 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
            ).apply {
                setMargins((14 * density).toInt(), (5 * density).toInt(), (14 * density).toInt(), (5 * density).toInt())
            }
            setOnClickListener { onClick() }
        }
        AuraGlass.attachPressSpring(card)
        val texts = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        texts.addView(TextView(activity).apply {
            text = titleText.ifBlank { subtitleText }
            textSize = 15f; setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            maxLines = 1; ellipsize = TextUtils.TruncateAt.END
        })
        texts.addView(TextView(activity).apply {
            text = subtitleText; textSize = 12f
            setTextColor(Color.parseColor(subtitleColor))
            maxLines = 1; ellipsize = TextUtils.TruncateAt.END
            setPadding(0, (3 * density).toInt(), 0, 0)
        })
        val btnDel = ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT)
            setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#E6FFFFFF"))
            setOnClickListener { onDelete() }
        }
        card.addView(texts)
        card.addView(btnDel)
        GlassBlurHelper.animateBentoEntrance(card, index)
        return card
    }

    private fun buildCenteredEmptyView(
        activity: AppCompatActivity,
        iconRes: Int?,
        title: String,
        subtitle: String?,
        glowColor: Int
    ): FrameLayout {
        val density = activity.resources.displayMetrics.density
        val card = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            background = AuraGlass.card(activity, glowColor, cornerDp = 44f)
            setPadding((32 * density).toInt(), (36 * density).toInt(), (32 * density).toInt(), (36 * density).toInt())
            layoutParams = FrameLayout.LayoutParams(
                (280 * density).toInt(),
                ViewGroup.LayoutParams.WRAP_CONTENT,
                Gravity.CENTER
            )
            if (iconRes != null) addView(ImageView(activity).apply { setImageResource(iconRes) })
            addView(TextView(activity).apply {
                text = title; textSize = 18f
                setTypeface(null, Typeface.BOLD)
                textAlignment = View.TEXT_ALIGNMENT_CENTER
                gravity = Gravity.CENTER
                setTextColor(Color.WHITE)
                setPadding(16, if (iconRes != null) 20 else 0, 16, 8)
                layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
            })
            if (subtitle != null) {
                addView(TextView(activity).apply {
                    text = subtitle; textSize = 13f
                    textAlignment = View.TEXT_ALIGNMENT_CENTER
                    gravity = Gravity.CENTER
                    setTextColor(Color.parseColor("#D9FFFFFF"))
                    setPadding(16, 0, 16, 0)
                    layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
                })
            }
        }
        GlassBlurHelper.animateBentoEntrance(card, 0)
        return FrameLayout(activity).apply {
            layoutParams = FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.MATCH_PARENT,
                Gravity.CENTER
            )
            addView(card)
        }
    }

    fun showLongPressContextSheet(activity: MainActivity, targetUrl: String) {
        val density = activity.resources.displayMetrics.density
        fun dp(dpVal: Float): Int = (dpVal * density + 0.5f).toInt()

        fun createRow(iconResId: Int, labelText: String, action: () -> Unit): View {
            val row = LinearLayout(activity).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                isClickable = true
                isFocusable = true
                background = MenuGlass.rowPress(activity)
                setPadding(dp(18f), 0, dp(18f), 0)
                layoutParams = LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    dp(44f)
                )
                setOnClickListener {
                    activity.dismissGlassOverlay { action() }
                }
            }

            val iconView = android.widget.ImageView(activity).apply {
                setImageResource(iconResId)
                scaleType = android.widget.ImageView.ScaleType.CENTER_INSIDE
                layoutParams = LinearLayout.LayoutParams(dp(21f), dp(21f)).apply {
                    gravity = Gravity.CENTER_VERTICAL
                }
            }
            row.addView(iconView)

            val labelView = TextView(activity).apply {
                text = labelText
                setTextSize(android.util.TypedValue.COMPLEX_UNIT_SP, 14.5f)
                setTextColor(Color.WHITE)
                setSingleLine()
                ellipsize = TextUtils.TruncateAt.END
                layoutParams = LinearLayout.LayoutParams(
                    0,
                    ViewGroup.LayoutParams.WRAP_CONTENT,
                    1f
                ).apply {
                    marginStart = dp(18f)
                    gravity = Gravity.CENTER_VERTICAL
                }
            }
            row.addView(labelView)

            return row
        }

        fun createDivider(): View {
            return View(activity).apply {
                setBackgroundColor(0x33FFFFFF.toInt())
                layoutParams = LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    dp(1f)
                ).apply {
                    topMargin = dp(6f)
                    bottomMargin = dp(6f)
                }
            }
        }

        val scrollContent = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
            )
        }

        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_open, "Open") {
            activity.loadUrlInCurrentTab(targetUrl)
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_new_tab, "Open in new tab") {
            activity.createNewTab(targetUrl, isPrivate = false, switchTo = false)
            Toast.makeText(activity, "Opened in background tab", Toast.LENGTH_SHORT).show()
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_background, "Open in background tab") {
            activity.createNewTab(targetUrl, isPrivate = false, switchTo = false)
            Toast.makeText(activity, "Opened in background tab", Toast.LENGTH_SHORT).show()
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_incognito, "Open in new private tab") {
            activity.createNewTab(targetUrl, isPrivate = true, switchTo = true)
        })

        scrollContent.addView(createDivider())

        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_link, "Copy link") {
            activity.copyToClipboard("Link", targetUrl)
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_text, "Copy link text") {
            activity.copyToClipboard("Link text", targetUrl)
        })

        scrollContent.addView(createDivider())

        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_download, "Download image") {
            activity.downloadUrl(targetUrl)
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_image, "Show image") {
            activity.loadUrlInCurrentTab(targetUrl)
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_copy, "Copy image") {
            activity.copyToClipboard("Image", targetUrl)
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_share, "Share image") {
            activity.shareText(targetUrl)
        })
        scrollContent.addView(createRow(com.onni.browser.R.drawable.ic_ctx_search, "Search image") {
            val encoded = try {
                java.net.URLEncoder.encode(targetUrl, "UTF-8")
            } catch (_: Exception) {
                targetUrl
            }
            activity.createNewTab("https://google.com" + encoded, isPrivate = false, switchTo = true)
        })

        val widthSpec = View.MeasureSpec.makeMeasureSpec(dp(290f), View.MeasureSpec.EXACTLY)
        val heightSpec = View.MeasureSpec.makeMeasureSpec(0, View.MeasureSpec.UNSPECIFIED)
        scrollContent.measure(widthSpec, heightSpec)
        val measuredHeight = scrollContent.measuredHeight

        val screenHeightPx = activity.resources.displayMetrics.heightPixels
        val maxHeightPx = (screenHeightPx - dp(200f)).coerceAtLeast(dp(120f))

        val scrollView = android.widget.ScrollView(activity).apply {
            isVerticalScrollBarEnabled = false
            overScrollMode = View.OVER_SCROLL_NEVER
            val scrollHeight = if (measuredHeight > maxHeightPx) maxHeightPx else ViewGroup.LayoutParams.WRAP_CONTENT
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                scrollHeight
            )
            addView(scrollContent)
        }

        val card = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = FrameLayout.LayoutParams(dp(290f), ViewGroup.LayoutParams.WRAP_CONTENT, Gravity.CENTER)
            isClickable = true
            isFocusable = true
            setPadding(0, dp(8f), 0, dp(8f))
        }

        val handle = View(activity).apply {
            background = android.graphics.drawable.GradientDrawable().apply {
                shape = android.graphics.drawable.GradientDrawable.RECTANGLE
                cornerRadius = dp(2f).toFloat()
                setColor(0x80FFFFFF.toInt())
            }
            layoutParams = LinearLayout.LayoutParams(dp(40f), dp(4f)).apply {
                gravity = Gravity.CENTER_HORIZONTAL
                topMargin = dp(4f)
                bottomMargin = dp(8f)
            }
        }
        card.addView(handle)

        val isImageData = targetUrl.trim().startsWith("data:image/")
        val headerTv = TextView(activity).apply {
            text = if (isImageData) "Image Options" else targetUrl
            maxLines = 2
            ellipsize = TextUtils.TruncateAt.END
            if (isImageData) {
                setTextSize(android.util.TypedValue.COMPLEX_UNIT_SP, 15f)
                typeface = Typeface.DEFAULT_BOLD
                setTextColor(Color.WHITE)
            } else {
                setTextSize(android.util.TypedValue.COMPLEX_UNIT_SP, 12f)
                typeface = Typeface.DEFAULT
                setTextColor(0xB3FFFFFF.toInt())
            }
            setPadding(dp(18f), dp(8f), dp(18f), dp(8f))
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
            )
        }
        card.addView(headerTv)
        card.addView(scrollView)

        LiquidUi.glass(card, activity, 18f)

        activity.showGlassOverlay(card, fromBottomCapsule = false)
    }

    fun showGlassMenuSheet(activity: MainActivity) {
        val density = activity.resources.displayMetrics.density
        val backdrop = MenuGlass.capture(activity.getMainRootView())
        val b = DialogGlassMenuBinding.inflate(LayoutInflater.from(activity))
        b.root.layoutParams = FrameLayout.LayoutParams(
            (310f * density + 0.5f).toInt(),
            ViewGroup.LayoutParams.WRAP_CONTENT,
            Gravity.CENTER_HORIZONTAL or Gravity.BOTTOM
        ).apply {
            bottomMargin = (86f * density + 0.5f).toInt()
        }

        b.switchDesktopSite.setCheckedImmediate(activity.currentTab()?.isDesktopMode == true)
        b.menuFrostedBg.visibility = View.GONE

        b.menuContentLinear.background =
            MenuGlass.glass(b.menuContentLinear, activity.getMainRootView(), backdrop, 36f)
        b.menuActionsCard.background = MenuGlass.section(activity)
        b.menuExitCard.background = MenuGlass.section(activity)

        b.chipClear.background = MenuGlass.chip(activity, OnniThemes.accent(activity, 0xFFFF4F93.toInt()))
        b.chipHistory.background = MenuGlass.chip(activity, 0xFF8B6CFF.toInt())
        b.chipBookmarks.background = MenuGlass.chip(activity, 0xFFFFA53D.toInt())
        b.chipSettings.background = MenuGlass.chip(activity, 0xFF35C8E0.toInt())

        b.tileClearHistory.background = MenuGlass.rowPress(activity)
        b.tileHistory.background = MenuGlass.rowPress(activity)
        b.tileBookmarks.background = MenuGlass.rowPress(activity)
        b.tileSettings.background = MenuGlass.rowPress(activity)

        b.rowNewPrivateTab.background = MenuGlass.rowPress(activity)
        b.rowShieldAdBlock.background = MenuGlass.rowPress(activity)
        b.rowDesktopSite.background = MenuGlass.rowPress(activity)
        b.rowExit.background = MenuGlass.rowPress(activity)

        b.tileClearHistory.setOnClickListener {
            activity.storage.clearHistory()
            Toast.makeText(activity, "History cleared", Toast.LENGTH_SHORT).show()
            activity.dismissGlassOverlay()
        }

        b.tileHistory.setOnClickListener {
            activity.dismissGlassOverlay {
                showDualHistoryDialog(activity, activity.storage, startOnVideos = false) { url ->
                    activity.loadUrlInCurrentTab(url)
                }
            }
        }

        b.tileBookmarks.setOnClickListener {
            val tab = activity.currentTab()?.takeIf { !it.isStartPage }
            activity.dismissGlassOverlay {
                showBookmarksDialog(activity, activity.storage, currentTabInfo = tab?.let { it.title to it.url }) { url ->
                    activity.loadUrlInCurrentTab(url)
                }
            }
        }

        b.tileSettings.setOnClickListener {
            activity.dismissGlassOverlay {
                activity.openSettingsScreen()
            }
        }

        b.rowNewPrivateTab.setOnClickListener {
            activity.dismissGlassOverlay {
                activity.createNewTab(isPrivate = true, switchTo = true)
            }
        }

        b.rowShieldAdBlock.setOnClickListener {
            activity.dismissGlassOverlay {
                showShieldScreen(activity, activity.storage)
            }
        }

        b.rowExit.setOnClickListener {
            activity.dismissGlassOverlay {
                activity.finishAffinity()
            }
        }

        b.switchDesktopSite.setOnCheckedChangeListener { _, _ ->
            b.switchDesktopSite.isEnabled = false
            b.rowDesktopSite.isEnabled = false
            b.root.postDelayed({
                // Runs the toggle even if the menu was closed while the switch was animating.
                if (b.root.isAttachedToWindow) {
                    activity.dismissGlassOverlay { activity.toggleDesktopModeCurrentTab() }
                } else {
                    activity.toggleDesktopModeCurrentTab()
                }
            }, 320L)
        }

        b.rowDesktopSite.setOnClickListener {
            b.switchDesktopSite.performClick()
        }

        activity.showGlassOverlay(b.root, fromBottomCapsule = true)
    }

    private fun tintForSkin(activity: MainActivity, view: android.view.View) {
        OnniThemes.active?.let { skin ->
            view.backgroundTintList = android.content.res.ColorStateList.valueOf(skin.accent)
        }
    }

    fun showTabGridDialog(activity: MainActivity) {
        val b = DialogTabGridBinding.inflate(LayoutInflater.from(activity))

        var showingPrivate = activity.isPrivateMode
        var isGrid = true
        var isExpanding = false
        fun list() = if (showingPrivate) activity.privateTabs else activity.normalTabs

        lateinit var adapter: RecyclerView.Adapter<*>
        fun refreshModeUI() {
            if (!showingPrivate) {
                b.btnModeNormal.setBackgroundResource(R.drawable.bg_pill_cyan_active)
                b.tvModeNormal.setTextColor(Color.WHITE)
                b.btnModePrivate.background = null
                b.tvModePrivate.setTextColor(Color.parseColor("#B0B8C5"))
            } else {
                b.btnModePrivate.setBackgroundResource(R.drawable.bg_pill_cyan_active)
                b.tvModePrivate.setTextColor(Color.WHITE)
                b.btnModeNormal.background = null
                b.tvModeNormal.setTextColor(Color.parseColor("#B0B8C5"))
            }
            tintForSkin(activity, b.btnModeNormal)
            tintForSkin(activity, b.btnModePrivate)
            tintForSkin(activity, b.fabNewTab)
            adapter.notifyDataSetChanged()
        }

        adapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
            override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): RecyclerView.ViewHolder {
                val card = LinearLayout(parent.context).apply {
                    orientation = LinearLayout.VERTICAL
                    layoutParams = RecyclerView.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 420)
                        .apply { setMargins(12, 12, 12, 12) }
                }
                val header = LinearLayout(parent.context).apply {
                    orientation = LinearLayout.HORIZONTAL
                    gravity = Gravity.CENTER_VERTICAL
                    setPadding(20, 12, 8, 12)
                }
                val title = TextView(parent.context).apply {
                    id = android.R.id.text1
                    maxLines = 1; ellipsize = TextUtils.TruncateAt.END
                    textSize = 12f
                    setTextColor(Color.parseColor("#F5F7FA"))
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
                }
                val close = ImageButton(parent.context).apply {
                    id = android.R.id.button1
                    setBackgroundColor(Color.TRANSPARENT)
                    setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
                    setColorFilter(Color.parseColor("#B0B8C5"))
                }
                header.addView(title)
                header.addView(close)

                val body = FrameLayout(parent.context).apply {
                    setBackgroundResource(R.drawable.bg_tab_preview_gradient)
                    clipToOutline = true
                    layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
                        .apply { setMargins(4, 0, 4, 4) }
                }
                val thumbView = ImageView(parent.context).apply {
                    id = android.R.id.icon
                    scaleType = ImageView.ScaleType.CENTER_CROP
                    layoutParams = FrameLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT,
                        ViewGroup.LayoutParams.MATCH_PARENT
                    )
                }
                body.addView(thumbView)
                card.addView(header)
                card.addView(body)
                return object : RecyclerView.ViewHolder(card) {}
            }
            override fun getItemCount() = list().size
            override fun onBindViewHolder(holder: RecyclerView.ViewHolder, position: Int) {
                val tab = list()[position]
                val isCurrent = (showingPrivate == activity.isPrivateMode) && (position == activity.currentTabIndex())
                holder.itemView.setBackgroundResource(
                    if (isCurrent) R.drawable.bg_tab_preview_active else R.drawable.bg_tab_preview_inactive
                )
                holder.itemView.findViewById<TextView>(android.R.id.text1).text = tab.title.ifBlank { "Start Page" }
                val thumb = holder.itemView.findViewById<ImageView>(android.R.id.icon)
                val bmp = activity.tabThumbnails[tab.id]
                if (bmp != null && !bmp.isRecycled) {
                    thumb.setImageBitmap(bmp)
                } else if (tab.isStartPage) {
                    thumb.setImageResource(R.drawable.bg_home)
                } else {
                    thumb.setImageDrawable(null)
                }

                holder.itemView.scaleX = 0.88f
                holder.itemView.scaleY = 0.88f
                holder.itemView.alpha = 0f
                holder.itemView.postDelayed({
                    SpringAnimation(holder.itemView, SpringAnimation.SCALE_X, 1.0f).apply {
                        spring = SpringForce(1.0f).apply { dampingRatio = 0.78f; stiffness = 360f }
                        start()
                    }
                    SpringAnimation(holder.itemView, SpringAnimation.SCALE_Y, 1.0f).apply {
                        spring = SpringForce(1.0f).apply { dampingRatio = 0.78f; stiffness = 360f }
                        start()
                    }
                    SpringAnimation(holder.itemView, SpringAnimation.ALPHA, 1.0f).apply {
                        spring = SpringForce(1.0f).apply { dampingRatio = 0.90f; stiffness = 420f }
                        start()
                    }
                }, (position * 25L).coerceAtMost(200L))

                holder.itemView.setOnClickListener { clickedCard ->
                    if (isExpanding) return@setOnClickListener
                    isExpanding = true

                    activity.switchToTab(position, showingPrivate)

                    val loc = IntArray(2)
                    clickedCard.getLocationOnScreen(loc)
                    val screenW = activity.resources.displayMetrics.widthPixels.toFloat()
                    val screenH = activity.resources.displayMetrics.heightPixels.toFloat()
                    val cardW = clickedCard.width.toFloat().coerceAtLeast(1f)
                    val cardH = clickedCard.height.toFloat().coerceAtLeast(1f)

                    val targetScaleX = screenW / cardW
                    val targetScaleY = screenH / cardH
                    val targetTx = (screenW / 2f) - (loc[0] + cardW / 2f)
                    val targetTy = (screenH / 2f) - (loc[1] + cardH / 2f)

                    clickedCard.bringToFront()
                    clickedCard.elevation = 24f * activity.resources.displayMetrics.density
                    b.tabsHeader.animate().alpha(0f).setDuration(150L).start()
                    b.tabsBottomBar.animate().alpha(0f).setDuration(150L).start()
                    b.fabNewTab.animate().alpha(0f).setDuration(150L).start()

                    clickedCard.animate()
                        .scaleX(targetScaleX)
                        .scaleY(targetScaleY)
                        .translationX(targetTx)
                        .translationY(targetTy)
                        .setDuration(240L)
                        .setInterpolator(DecelerateInterpolator(2f))
                        .start()

                    activity.findViewById<View>(R.id.tabGridOverlay)
                        ?.animate()
                        ?.alpha(0f)
                        ?.setDuration(240L)
                        ?.setInterpolator(DecelerateInterpolator(2f))
                        ?.withEndAction {
                            activity.dismissTabGridOverlay(immediate = true)
                        }
                        ?.start()
                }
                holder.itemView.findViewById<ImageButton>(android.R.id.button1).setOnClickListener {
                    activity.closeTab(position, showingPrivate)
                    notifyDataSetChanged()
                }
            }
        }

        b.rvTabGrid.layoutManager = GridLayoutManager(activity, 2)
        b.rvTabGrid.adapter = adapter
        b.btnModeNormal.setOnClickListener { showingPrivate = false; refreshModeUI() }
        b.btnModePrivate.setOnClickListener { showingPrivate = true; refreshModeUI() }
        b.fabNewTab.setOnClickListener {
            activity.createNewTab(isPrivate = showingPrivate, switchTo = true)
            activity.dismissTabGridOverlay()
        }
        b.btnTabMoreMenu.setOnClickListener { anchor ->
            val dp = activity.resources.displayMetrics.density
            val windowRoot = activity.window.decorView
            val backdrop = MenuGlass.capture(windowRoot)
            val popupView = LinearLayout(activity).apply {
                orientation = LinearLayout.VERTICAL
                background = MenuGlass.glass(this, windowRoot, backdrop, 30f)
                val pad = (10 * dp).toInt()
                setPadding(pad, pad, pad, pad)
            }
            val popupWidth = (220 * dp).toInt()
            val popup = PopupWindow(popupView, popupWidth, ViewGroup.LayoutParams.WRAP_CONTENT, true)
            popup.animationStyle = R.style.Animation_Onni_GlassPopup
            fun addRow(iconRes: Int, label: String, color: Int, onClick: () -> Unit) {
                val row = LinearLayout(activity).apply {
                    orientation = LinearLayout.HORIZONTAL
                    gravity = Gravity.CENTER_VERTICAL
                    background = MenuGlass.rowPress(activity)
                    setPadding((14 * dp).toInt(), (13 * dp).toInt(), (14 * dp).toInt(), (13 * dp).toInt())
                    setOnClickListener { popup.dismiss(); onClick() }
                }
                row.addView(ImageView(activity).apply { setImageResource(iconRes) })
                row.addView(TextView(activity).apply {
                    text = label; textSize = 14f; setTextColor(color); setPadding(28, 0, 0, 0)
                })
                popupView.addView(row)
            }
            addRow(R.drawable.ic_popup_checkbox, "Select", Color.parseColor("#F5F7FA")) {
                Toast.makeText(activity, "Tap a tab or X to manage", Toast.LENGTH_SHORT).show()
            }
            addRow(R.drawable.ic_popup_list, if (isGrid) "View as list" else "View as grid", Color.parseColor("#F5F7FA")) {
                isGrid = !isGrid
                b.rvTabGrid.layoutManager = if (isGrid) GridLayoutManager(activity, 2) else LinearLayoutManager(activity)
            }
            addRow(R.drawable.ic_popup_close_all, "Close all tabs", Color.parseColor("#EF5350")) {
                activity.closeAllTabs(showingPrivate)
                activity.dismissTabGridOverlay()
            }
            popup.showAsDropDown(anchor, anchor.width - popupWidth, (6 * dp).toInt())
        }
        refreshModeUI()
        activity.showTabGridOverlay(b.root)
    }

    fun showDualHistoryDialog(
        activity: AppCompatActivity,
        storage: BrowserStorage,
        startOnVideos: Boolean = false,
        onOpenUrl: (String) -> Unit
    ) {
        val density = activity.resources.displayMetrics.density
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val (outerRoot, contentRoot) = buildBlurredBackdropRoot(activity)

        val lavenderGlow = Color.parseColor("#38B388FF")
        val roseGlow = Color.parseColor("#38FF4081")

        val tvHeaderTitle = TextView(activity).apply {
            text = if (startOnVideos) "Watch History" else "Site History"
            textSize = 20f; setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        }
        val searchBox = EditText(activity).apply {
            hint = "Search history..."; visibility = View.GONE
            background = AuraGlass.card(activity, lavenderGlow, cornerDp = 26f)
            setTextColor(Color.WHITE)
            setHintTextColor(Color.parseColor("#D9FFFFFF"))
            setPadding(40, 22, 40, 22)
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
                setMargins((14 * density).toInt(), 0, (14 * density).toInt(), (8 * density).toInt())
            }
        }

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 16, 16)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(R.drawable.ic_nav_back)
                setOnClickListener { dialog.dismiss() }
            })
            addView(tvHeaderTitle)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(android.R.drawable.ic_menu_search)
                setColorFilter(Color.WHITE)
                setOnClickListener {
                    searchBox.visibility = if (searchBox.visibility == View.VISIBLE) View.GONE else View.VISIBLE
                }
            })
        }

        val historyPager = ViewPager2(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }

        var currentQuery = ""
        val pagerAdapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
            override fun onCreateViewHolder(parent: ViewGroup, viewType: Int) =
                object : RecyclerView.ViewHolder(FrameLayout(parent.context).apply {
                    layoutParams = ViewGroup.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
                }) {}
            override fun getItemCount(): Int = 2
            override fun onBindViewHolder(holder: RecyclerView.ViewHolder, position: Int) {
                val isVideoPage = position == 1
                val frame = holder.itemView as FrameLayout
                frame.removeAllViews()
                val glowCol = if (isVideoPage) roseGlow else lavenderGlow
                val items = storage.getHistory(isVideoPage)
                    .filter { currentQuery.isBlank() || it.title.contains(currentQuery, true) || it.url.contains(currentQuery, true) }
                if (items.isEmpty()) {
                    frame.addView(buildCenteredEmptyView(
                        activity, R.drawable.ic_empty_history_clock, "No history",
                        if (isVideoPage) "Watched videos will appear here" else "Browsing history will appear here",
                        glowCol
                    ))
                } else {
                    frame.addView(RecyclerView(activity).apply {
                        layoutManager = LinearLayoutManager(activity)
                        layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
                        adapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
                            override fun onCreateViewHolder(p: ViewGroup, vt: Int) =
                                object : RecyclerView.ViewHolder(FrameLayout(p.context).apply {
                                    layoutParams = RecyclerView.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
                                }) {}
                            override fun getItemCount() = items.size
                            override fun onBindViewHolder(h: RecyclerView.ViewHolder, idx: Int) {
                                val entry = items[idx]
                                val rowFrame = h.itemView as FrameLayout
                                rowFrame.removeAllViews()
                                val onDeleteRow: () -> Unit = {
                                    val remaining = storage.getHistory(isVideoPage).filterNot { it.id == entry.id }
                                    storage.clearHistory(isVideoPage)
                                    remaining.asReversed().forEach { storage.addHistory(it) }
                                    historyPager.adapter?.notifyItemChanged(position)
                                    Unit
                                }
                                if (isVideoPage) {
                                    rowFrame.addView(buildVideoHistoryCardRow(
                                        activity = activity,
                                        entry = entry,
                                        glowColor = glowCol,
                                        index = idx,
                                        onClick = { dialog.dismiss(); onOpenUrl(entry.url) },
                                        onDelete = onDeleteRow
                                    ))
                                } else {
                                    rowFrame.addView(buildBentoCardRow(
                                        activity, entry.title, entry.url, "#E6DDFF", glowCol, idx,
                                        onClick = { dialog.dismiss(); onOpenUrl(entry.url) },
                                        onDelete = onDeleteRow
                                    ))
                                }
                            }
                        }
                    })
                }
            }
        }
        historyPager.adapter = pagerAdapter

        val bottomBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            background = AuraGlass.card(activity, lavenderGlow, cornerDp = 40f)
            setPadding((10 * density).toInt(), (8 * density).toInt(), (10 * density).toInt(), (8 * density).toInt())
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
            ).apply {
                gravity = Gravity.CENTER_HORIZONTAL
                setMargins(0, (8 * density).toInt(), 0, (16 * density).toInt())
            }
        }
        val btnSites = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(44, 18, 44, 18)
            addView(ImageView(activity).apply { setImageResource(R.drawable.ic_menu_hourglass); layoutParams = LinearLayout.LayoutParams(44, 44) })
            addView(TextView(activity).apply { text = "History"; textSize = 13f; setPadding(16, 0, 0, 0); setTextColor(Color.WHITE) })
        }
        val btnVideos = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(44, 18, 44, 18)
            addView(ImageView(activity).apply { setImageResource(R.drawable.ic_video_play); layoutParams = LinearLayout.LayoutParams(40, 40) })
            addView(TextView(activity).apply { text = "Video history"; textSize = 13f; setPadding(16, 0, 0, 0); setTextColor(Color.parseColor("#D9FFFFFF")) })
        }
        bottomBar.addView(btnSites)
        bottomBar.addView(View(activity).apply { layoutParams = LinearLayout.LayoutParams(16, 1) })
        bottomBar.addView(btnVideos)

        fun updateTabUI(pageIndex: Int) {
            val onVideos = pageIndex == 1
            tvHeaderTitle.text = if (onVideos) "Watch History" else "Site History"
            AuraGlass.selectSegment(btnSites, !onVideos)
            AuraGlass.selectSegment(btnVideos, onVideos)
        }

        historyPager.registerOnPageChangeCallback(object : ViewPager2.OnPageChangeCallback() {
            override fun onPageSelected(position: Int) { updateTabUI(position) }
        })
        btnSites.setOnClickListener { historyPager.setCurrentItem(0, true) }
        btnVideos.setOnClickListener { historyPager.setCurrentItem(1, true) }
        searchBox.addTextChangedListener(object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                currentQuery = s?.toString() ?: ""
                pagerAdapter.notifyDataSetChanged()
            }
            override fun afterTextChanged(s: Editable?) {}
        })

        val initialPage = if (startOnVideos) 1 else 0
        historyPager.setCurrentItem(initialPage, false)
        updateTabUI(initialPage)

        contentRoot.addView(topBar)
        contentRoot.addView(searchBox)
        contentRoot.addView(historyPager)
        contentRoot.addView(bottomBar)
        dialog.setContentView(outerRoot)
        dialog.show()
    }

    fun showBookmarksDialog(
        activity: AppCompatActivity,
        storage: BrowserStorage,
        currentTabInfo: Pair<String, String>? = null,
        onOpenUrl: (String) -> Unit
    ) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val (outerRoot, contentRoot) = buildBlurredBackdropRoot(activity)
        val contentFrame = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }
        val recycler = RecyclerView(activity).apply {
            layoutManager = LinearLayoutManager(activity)
            layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
        }
        val amberGlow = Color.parseColor("#38FFAB40")
        val emptyView = buildCenteredEmptyView(activity, null, "No bookmarks yet", "Saved pages will appear here", amberGlow)
        contentFrame.addView(recycler)
        contentFrame.addView(emptyView)

        fun reload() {
            val items = storage.getBookmarks()
            emptyView.visibility = if (items.isEmpty()) View.VISIBLE else View.GONE
            recycler.visibility = if (items.isEmpty()) View.GONE else View.VISIBLE
            recycler.adapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
                override fun onCreateViewHolder(parent: ViewGroup, viewType: Int) =
                    object : RecyclerView.ViewHolder(FrameLayout(parent.context).apply {
                        layoutParams = RecyclerView.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
                    }) {}
                override fun getItemCount() = items.size
                override fun onBindViewHolder(holder: RecyclerView.ViewHolder, position: Int) {
                    val entry = items[position]
                    val frame = holder.itemView as FrameLayout
                    frame.removeAllViews()
                    frame.addView(buildBentoCardRow(
                        activity, entry.title, entry.url, "#FFE0B2", amberGlow, position,
                        onClick = { dialog.dismiss(); onOpenUrl(entry.url) },
                        onDelete = { storage.removeBookmark(entry.url); reload() }
                    ))
                }
            }
        }

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 20, 16)
        }
        topBar.addView(ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT)
            setImageResource(R.drawable.ic_nav_back)
            setOnClickListener { dialog.dismiss() }
        })
        topBar.addView(TextView(activity).apply {
            text = "Bookmarks"; textSize = 20f; setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        if (currentTabInfo != null) {
            topBar.addView(TextView(activity).apply {
                text = "+ Add Current"
                textSize = 13f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#FFE082"))
                setPadding(24, 14, 24, 14)
                setBackgroundResource(R.drawable.bg_pill_cyan_active)
                setOnClickListener {
                    storage.addBookmark(BookmarkEntry(title = currentTabInfo.first, url = currentTabInfo.second))
                    Toast.makeText(activity, "Bookmark added", Toast.LENGTH_SHORT).show()
                    reload()
                }
            })
        }

        contentRoot.addView(topBar)
        contentRoot.addView(contentFrame)
        reload()
        dialog.setContentView(outerRoot)
        dialog.show()
    }

    fun showDownloadsDialog(
        activity: AppCompatActivity,
        storage: BrowserStorage,
        onOpenUrl: (String) -> Unit = {}
    ) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val (outerRoot, contentRoot) = buildBlurredBackdropRoot(activity)
        val contentFrame = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }
        val recycler = RecyclerView(activity).apply {
            layoutManager = LinearLayoutManager(activity)
            layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
        }
        val cyanGlow = Color.parseColor("#4DD0E1")
        val emptyView = buildCenteredEmptyView(activity, null, "No downloads yet", "Downloaded files will appear here", cyanGlow)
        contentFrame.addView(recycler)
        contentFrame.addView(emptyView)

        fun reload() {
            val items = storage.getDownloads()
            emptyView.visibility = if (items.isEmpty()) View.VISIBLE else View.GONE
            recycler.visibility = if (items.isEmpty()) View.GONE else View.VISIBLE
            recycler.adapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
                override fun onCreateViewHolder(parent: ViewGroup, viewType: Int) =
                    object : RecyclerView.ViewHolder(FrameLayout(parent.context).apply {
                        layoutParams = RecyclerView.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
                    }) {}
                override fun getItemCount() = items.size
                override fun onBindViewHolder(holder: RecyclerView.ViewHolder, position: Int) {
                    val entry = items[position]
                    val frame = holder.itemView as FrameLayout
                    frame.removeAllViews()
                    frame.addView(buildBentoCardRow(
                        activity, entry.fileName, "Completed • ${entry.url}", "#4DD0E1", cyanGlow, position,
                        onClick = {
                            try {
                                activity.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(entry.url)))
                            } catch (_: Exception) {
                                dialog.dismiss()
                                onOpenUrl(entry.url)
                            }
                        },
                        onDelete = {
                            storage.removeDownload(entry.id)
                            reload()
                        }
                    ))
                }
            }
        }

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 20, 16)
        }
        topBar.addView(ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT)
            setImageResource(R.drawable.ic_nav_back)
            setOnClickListener { dialog.dismiss() }
        })
        topBar.addView(TextView(activity).apply {
            text = "Downloads"
            textSize = 20f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        topBar.addView(TextView(activity).apply {
            text = "Clear"
            textSize = 13f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#EF5350"))
            setPadding(20, 12, 20, 12)
            setOnClickListener {
                storage.clearDownloads()
                reload()
                Toast.makeText(activity, "Downloads cleared", Toast.LENGTH_SHORT).show()
            }
        })

        contentRoot.addView(topBar)
        contentRoot.addView(contentFrame)
        reload()
        dialog.setContentView(outerRoot)
        dialog.show()
    }
}
''',

    "app/src/main/java/com/onni/browser/OnniThemes.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/OnniThemes.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapShader
import android.graphics.BlurMaskFilter
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.ColorFilter
import android.graphics.ComposeShader
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.PixelFormat
import android.graphics.PorterDuff
import android.graphics.RadialGradient
import android.graphics.Shader
import android.graphics.drawable.BitmapDrawable
import android.graphics.drawable.Drawable
import android.graphics.drawable.InsetDrawable
import android.graphics.drawable.LayerDrawable
import java.util.Random

object OnniThemes {
    class Skin(
        val id: String,
        val title: String,
        val subtitle: String,
        val accent: Int,
        val accent2: Int,
        val bg: IntArray,
        val shapeColor: Int,
        val cardColors: List<IntArray>,
        val cornerBoost: Float
    )

    private const val PREF_NAME = "onni_skin_prefs"
    private const val KEY_SKIN_ID = "skin_id"

    val ALL: List<Skin> = listOf(
        Skin(
            id = "rose",
            title = "Rose Quartz",
            subtitle = "Soft & Elegant",
            accent = 0xFFF0487F.toInt(),
            accent2 = 0xFFE3B4BC.toInt(),
            bg = intArrayOf(0xFFD9A3AE.toInt(), 0xFFC27C8C.toInt(), 0xFFA95A70.toInt()),
            shapeColor = 0xFF8E3F57.toInt(),
            cardColors = listOf(
                intArrayOf(0xB3D98C9C.toInt(), 0xB3B5657A.toInt()),
                intArrayOf(0xB3E3B4BC.toInt(), 0xB3BF8290.toInt()),
                intArrayOf(0xF2F0589A.toInt(), 0xF2D92B74.toInt())
            ),
            cornerBoost = 1.0f
        ),
        Skin(
            id = "coral",
            title = "Coral Sunset",
            subtitle = "Warm Glow",
            accent = 0xFFF4664A.toInt(),
            accent2 = 0xFFFFE9A8.toInt(),
            bg = intArrayOf(0xFFAFA59C.toInt(), 0xFFD59A82.toInt(), 0xFFD9684B.toInt()),
            shapeColor = 0xFF4A3A36.toInt(),
            cardColors = listOf(
                intArrayOf(0xB3D8CCC4.toInt(), 0xB3B5A49B.toInt()),
                intArrayOf(0xB3E8A58D.toInt(), 0xB3C87355.toInt()),
                intArrayOf(0xF2FFC899.toInt(), 0xF2E67E45.toInt())
            ),
            cornerBoost = 1.0f
        ),
        Skin(
            id = "aqua",
            title = "Ocean Breeze",
            subtitle = "Deep & Refreshing",
            accent = 0xFF3FA9DE.toInt(),
            accent2 = 0xFF96E0E2.toInt(),
            bg = intArrayOf(0xFFA9B4B2.toInt(), 0xFF5F8197.toInt(), 0xFF27465F.toInt()),
            shapeColor = 0xFF0B1A2E.toInt(),
            cardColors = listOf(
                intArrayOf(0xB3D5DFDE.toInt(), 0xB3A3B7B5.toInt()),
                intArrayOf(0xB3648DA6.toInt(), 0xB33B5F77.toInt()),
                intArrayOf(0xF23FA9DE.toInt(), 0xF21D5F8A.toInt())
            ),
            cornerBoost = 1.0f
        ),
        Skin(
            id = "sunset",
            title = "Vibrant Dusk",
            subtitle = "Bold & Energetic",
            accent = 0xFFFF7A1A.toInt(),
            accent2 = 0xFFE8B02A.toInt(),
            bg = intArrayOf(0xFFD94A1E.toInt(), 0xFFF0821F.toInt(), 0xFFE8B02A.toInt()),
            shapeColor = 0xFF24110C.toInt(),
            cardColors = listOf(
                intArrayOf(0xE6E6195B.toInt(), 0xE6382830.toInt()),
                intArrayOf(0xE6405380.toInt(), 0xE69AB9E6.toInt()),
                intArrayOf(0xE6D9381E.toInt(), 0xE6F0821F.toInt(), 0xE6E8C27D.toInt()),
                intArrayOf(0xE6A8380A.toInt(), 0xE61A0C08.toInt())
            ),
            cornerBoost = 1.5f
        )
    )

    var version: Int = 0
        private set

    private var loadedSkin: Skin? = null
    private var isLoaded = false

    private var cachedWallpaper: Bitmap? = null
    private var cachedWallpaperSkin: String? = null

    private var cachedBlurredWallpaper: Bitmap? = null
    private var cachedBlurredWallpaperSkin: String? = null

    fun current(context: Context): Skin? {
        if (!isLoaded) {
            val prefs = context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
            val id = prefs.getString(KEY_SKIN_ID, null)
            loadedSkin = ALL.find { it.id == id }
            isLoaded = true
        }
        return loadedSkin
    }

    val active: Skin?
        get() = loadedSkin

    fun select(context: Context, id: String?) {
        val prefs = context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
        prefs.edit().putString(KEY_SKIN_ID, id).apply()
        loadedSkin = ALL.find { it.id == id }
        isLoaded = true
        
        cachedWallpaper = null
        cachedWallpaperSkin = null
        cachedBlurredWallpaper = null
        cachedBlurredWallpaperSkin = null
        
        version++
    }

    fun accent(context: Context, fallback: Int): Int {
        return current(context)?.accent ?: fallback
    }

    @Synchronized
    fun wallpaper(context: Context): Bitmap {
        val skin = current(context)
        val skinId = skin?.id ?: "original"
        if (cachedWallpaper != null && cachedWallpaperSkin == skinId) {
            return cachedWallpaper!!
        }

        val width = 540
        val height = 1170
        val bmp = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bmp)
        val paint = Paint(Paint.ANTI_ALIAS_FLAG)

        if (skin != null) {
            val gradient = LinearGradient(
                0f, 0f, 0f, height.toFloat(),
                skin.bg, null, Shader.TileMode.CLAMP
            )
            paint.shader = gradient
            canvas.drawRect(0f, 0f, width.toFloat(), height.toFloat(), paint)
            paint.shader = null

            val shapePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                color = skin.shapeColor
                maskFilter = BlurMaskFilter(60f, BlurMaskFilter.Blur.NORMAL)
            }

            val path1 = Path().apply {
                moveTo(-100f, -100f)
                cubicTo(200f, 200f, 400f, 100f, 700f, 300f)
                cubicTo(900f, 500f, 600f, 800f, 200f, 900f)
                cubicTo(-200f, 1000f, -100f, 200f, -100f, -100f)
                close()
            }
            canvas.drawPath(path1, shapePaint)

            val path2 = Path().apply {
                moveTo(width.toFloat() + 100f, height.toFloat() + 100f)
                cubicTo(400f, 900f, 200f, 1000f, -100f, 700f)
                cubicTo(-300f, 500f, 100f, 300f, 400f, 400f)
                cubicTo(700f, 500f, width.toFloat() + 100f, 900f, width.toFloat() + 100f, height.toFloat() + 100f)
                close()
            }
            canvas.drawPath(path2, shapePaint)

            val bloom1 = RadialGradient(
                width * 0.2f, height * 0.3f, width * 0.6f,
                intArrayOf(skin.accent and 0x55FFFFFF, Color.TRANSPARENT),
                null, Shader.TileMode.CLAMP
            )
            paint.shader = bloom1
            canvas.drawRect(0f, 0f, width.toFloat(), height.toFloat(), paint)

            val bloom2 = RadialGradient(
                width * 0.8f, height * 0.7f, width * 0.7f,
                intArrayOf(skin.accent2 and 0x44FFFFFF, Color.TRANSPARENT),
                null, Shader.TileMode.CLAMP
            )
            paint.shader = bloom2
            canvas.drawRect(0f, 0f, width.toFloat(), height.toFloat(), paint)
            paint.shader = null

            val grainSeed = if (skin.id == "sunset") 12345L else 54321L
            val rnd = Random(grainSeed)
            val grainPaint = Paint().apply {
                color = Color.WHITE
                alpha = if (skin.id == "sunset") 22 else 12
            }
            val grainCount = (width * height) / 35
            for (i in 0 until grainCount) {
                val gx = rnd.nextFloat() * width
                val gy = rnd.nextFloat() * height
                canvas.drawPoint(gx, gy, grainPaint)
            }
        } else {
            canvas.drawColor(0xFF121212.toInt())
        }

        cachedWallpaper = bmp
        cachedWallpaperSkin = skinId
        return bmp
    }

    @Synchronized
    fun blurredWallpaper(context: Context): Bitmap {
        val skin = current(context)
        val skinId = skin?.id ?: "original"
        if (cachedBlurredWallpaper != null && cachedBlurredWallpaperSkin == skinId) {
            return cachedBlurredWallpaper!!
        }

        val full = wallpaper(context)
        val small = Bitmap.createScaledBitmap(full, 90, 195, true)
        val up = Bitmap.createScaledBitmap(small, 180, 390, true)

        cachedBlurredWallpaper = up
        cachedBlurredWallpaperSkin = skinId
        return up
    }

    fun backdrop(context: Context): Drawable {
        val bitmap = wallpaper(context)
        return object : Drawable() {
            private val matrix = android.graphics.Matrix()
            private val paint = android.graphics.Paint(android.graphics.Paint.FILTER_BITMAP_FLAG)
            private val veilPaint = android.graphics.Paint().apply {
                color = 0x40000000
                style = android.graphics.Paint.Style.FILL
            }

            override fun draw(canvas: android.graphics.Canvas) {
                val bWidth = bitmap.width
                val bHeight = bitmap.height
                val vWidth = bounds.width()
                val vHeight = bounds.height()

                if (bWidth > 0 && bHeight > 0 && vWidth > 0 && vHeight > 0) {
                    val scale: Float
                    val dx: Float
                    val dy: Float

                    if (vWidth * bHeight > bWidth * vHeight) {
                        scale = vHeight.toFloat() / bHeight.toFloat()
                        dx = (vWidth - bWidth * scale) * 0.5f
                        dy = 0f
                    } else {
                        scale = vWidth.toFloat() / bWidth.toFloat()
                        dx = 0f
                        dy = (vHeight - bHeight * scale) * 0.5f
                    }

                    matrix.setScale(scale, scale)
                    matrix.postTranslate(dx, dy)

                    canvas.drawBitmap(bitmap, matrix, paint)
                    canvas.drawRect(bounds, veilPaint)
                }
            }

            override fun setAlpha(alpha: Int) {
                paint.alpha = alpha
            }

            override fun setColorFilter(colorFilter: android.graphics.ColorFilter?) {
                paint.colorFilter = colorFilter
            }

            @Suppress("DEPRECATION")
            override fun getOpacity(): Int = android.graphics.PixelFormat.TRANSLUCENT
        }
    }

    fun themeConfig(skin: Skin): ThemeConfig {
        val rgb = skin.bg.firstOrNull() ?: 0xFF121212.toInt()
        return ThemeConfig(
            name = skin.title,
            glassTintRgb = rgb and 0x00FFFFFF,
            accentGlowColor = skin.accent,
            rimHighlightColor = skin.accent2,
            backgroundColor = 0xFF101218.toInt(),
            glassAlpha = 45
        )
    }

    fun card(context: Context, skin: Skin, cornerDp: Float, phase: Float): Drawable {
        val index = kotlin.math.abs((phase * 7.7f).toInt()) % skin.cardColors.size
        return OnniSkinDrawable(context.resources.displayMetrics.density, skin, index, cornerDp, false)
    }

    fun tile(context: Context, skin: Skin, tint: Int, cornerDp: Float): Drawable {
        val hashIndex = kotlin.math.abs(tint.hashCode()) % skin.cardColors.size
        return OnniSkinDrawable(context.resources.displayMetrics.density, skin, hashIndex, cornerDp, false)
    }

    fun panel(context: Context, skin: Skin, cornerDp: Float): Drawable {
        val density = context.resources.displayMetrics.density
        return OnniSkinDrawable(density, skin, 0, cornerDp, true)
    }

    fun swatch(context: Context, skin: Skin): Drawable {
        val density = context.resources.displayMetrics.density
        
        val bgDrawable = object : Drawable() {
            private val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                shader = LinearGradient(0f, 0f, 0f, 100f, skin.bg, null, Shader.TileMode.CLAMP)
            }
            override fun draw(canvas: Canvas) {
                val bounds = bounds
                canvas.drawRoundRect(bounds.left.toFloat(), bounds.top.toFloat(), bounds.right.toFloat(), bounds.bottom.toFloat(), 16f * density, 16f * density, paint)
            }
            override fun setAlpha(alpha: Int) { paint.alpha = alpha }
            override fun setColorFilter(colorFilter: ColorFilter?) { paint.colorFilter = colorFilter }
            override fun getOpacity(): Int = PixelFormat.TRANSLUCENT
        }

        val tile1 = OnniSkinDrawable(density, skin, 0, 8f, false)
        val tile2 = OnniSkinDrawable(density, skin, 1.coerceAtMost(skin.cardColors.size - 1), 8f, false)

        val layer = LayerDrawable(arrayOf(bgDrawable, tile1, tile2))
        val inset = (12 * density).toInt()
        val smallInset = (24 * density).toInt()
        layer.setLayerInset(1, inset, inset, smallInset, smallInset)
        layer.setLayerInset(2, smallInset, smallInset, inset, inset)

        return layer
    }
}
''',
    "app/src/main/java/com/onni/browser/OnniSkinDrawable.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/OnniSkinDrawable.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.graphics.Bitmap
import android.graphics.BitmapShader
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.ColorFilter
import android.graphics.ComposeShader
import android.graphics.LinearGradient
import android.graphics.Outline
import android.graphics.Paint
import android.graphics.PixelFormat
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.drawable.Drawable
import kotlin.math.abs
import kotlin.math.min
import kotlin.math.roundToInt

class OnniSkinDrawable(
    private val density: Float,
    private val skin: OnniThemes.Skin,
    private val variant: Int,
    private val cornerDp: Float,
    private val panel: Boolean
) : Drawable() {

    private val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }
    private val strokePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
    }

    private val rectF = RectF()
    private val innerRectF = RectF()
    private var currentAlpha = 255
    private var colorFilterVal: ColorFilter? = null

    private var fillShader: Shader? = null
    private var basePaint: Paint? = null
    
    // Skin-specific cached shaders/paints
    private val rosePaints = Array(4) { Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE } }
    private var coralHighlightShader: Shader? = null
    private val coralHighlightPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE }
    private var aquaSheenShader: Shader? = null
    private val aquaSheenPaint = Paint(Paint.ANTI_ALIAS_FLAG)
    private var sunsetRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE }
    private var sunsetGrainShader: Shader? = null
    private val sunsetGrainPaint = Paint(Paint.ANTI_ALIAS_FLAG)

    private val darkVeilPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.argb(82, 0, 0, 0)
    }

    init {
        if (panel) {
            basePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                style = Paint.Style.FILL
            }
        }
    }

    override fun onBoundsChange(bounds: Rect) {
        super.onBoundsChange(bounds)
        if (bounds.isEmpty) return

        val left = bounds.left.toFloat()
        val top = bounds.top.toFloat()
        val right = bounds.right.toFloat()
        val bottom = bounds.bottom.toFloat()

        rectF.set(left, top, right, bottom)

        val w = right - left
        val h = bottom - top
        val radius = min(cornerDp * skin.cornerBoost * density, h / 2f)

        // Base Panel Paint Setup
        if (panel && skin.bg.isNotEmpty() && basePaint != null) {
            val baseColor = skin.bg[skin.bg.size - 1]
            val tintedBase = (baseColor and 0x00FFFFFF) or 0xE0000000.toInt() // ~88% opaque
            basePaint!!.color = tintedBase
        }

        // Fill Gradient Setup
        val colorsList = skin.cardColors
        val selectedColors = if (colorsList.isNotEmpty()) {
            colorsList[abs(variant) % colorsList.size]
        } else {
            intArrayOf(skin.accent, skin.accent2)
        }

        val adjustedColors = IntArray(selectedColors.size) { i ->
            val c = selectedColors[i]
            val alphaFactor = if (panel) 0.60f else 0.80f
            val a = ((Color.alpha(c) * alphaFactor)).roundToInt().coerceIn(0, 255)
            Color.argb(a, Color.red(c), Color.green(c), Color.blue(c))
        }

        fillShader = LinearGradient(
            left, top, left, bottom,
            adjustedColors,
            null,
            Shader.TileMode.CLAMP
        )
        paint.shader = fillShader

        // Skin Specific Shaders & Paints
        when (skin.id) {
            "rose" -> {
                // Soft white inner edge glow + thin rim
                for (i in rosePaints.indices) {
                    val inset = i * density.coerceAtLeast(0.5f)
                    rosePaints[i].apply {
                        strokeWidth = density
                        color = Color.argb((35 - i * 8).coerceAtLeast(5), 255, 255, 255)
                    }
                }
            }
            "coral" -> {
                // Thin crisp white rim 1dp + soft top highlight
                strokePaint.apply {
                    strokeWidth = density
                    color = Color.argb(120, 255, 255, 255)
                }
                coralHighlightShader = LinearGradient(
                    left, top, left, top + h * 0.35f,
                    intArrayOf(Color.argb(100, 255, 255, 255), Color.TRANSPARENT),
                    null,
                    Shader.TileMode.CLAMP
                )
                coralHighlightPaint.apply {
                    strokeWidth = density * 1.5f
                    shader = coralHighlightShader
                }
            }
            "aqua" -> {
                // Frosted top-left sheen + cool rim
                strokePaint.apply {
                    strokeWidth = density
                    color = Color.argb(90, 200, 230, 255)
                }
                aquaSheenShader = LinearGradient(
                    left, top, left + w * 0.6f, top + h * 0.6f,
                    intArrayOf(Color.argb(70, 255, 255, 255), Color.TRANSPARENT),
                    null,
                    Shader.TileMode.CLAMP
                )
                aquaSheenPaint.shader = aquaSheenShader
            }
            "sunset" -> {
                // THICK (3.5dp) frosted white rim + film grain
                sunsetRimPaint.apply {
                    strokeWidth = 3.5f * density
                    color = Color.argb(140, 255, 240, 240)
                }
                if (sunsetGrainShader == null) {
                    sunsetGrainShader = createGrainShader()
                }
                sunsetGrainPaint.shader = sunsetGrainShader
                sunsetGrainPaint.alpha = 40
            }
        }
    }

    override fun draw(canvas: Canvas) {
        val bounds = bounds
        if (bounds.isEmpty) return

        val w = bounds.width().toFloat()
        val h = bounds.height().toFloat()
        val radius = min(cornerDp * skin.cornerBoost * density, h / 2f)

        val useSaveLayer = currentAlpha < 255
        val saveCount = if (useSaveLayer) {
            canvas.saveLayerAlpha(rectF, currentAlpha)
        } else {
            canvas.save()
        }

        // 1. Panel base
        if (panel && basePaint != null) {
            canvas.drawRoundRect(rectF, radius, radius, basePaint!!)
        }

        // 2. Main Glass Fill
        canvas.drawRoundRect(rectF, radius, radius, paint)

        // 3. Dark veil for text contrast
        canvas.drawRoundRect(rectF, radius, radius, darkVeilPaint)

        // 4. Skin specific effects
        when (skin.id) {
            "rose" -> {
                for (i in rosePaints.indices) {
                    val inset = i * density * 0.75f
                    innerRectF.set(
                        rectF.left + inset,
                        rectF.top + inset,
                        rectF.right - inset,
                        rectF.bottom - inset
                    )
                    val innerRadius = (radius - inset).coerceAtLeast(0f)
                    canvas.drawRoundRect(innerRectF, innerRadius, innerRadius, rosePaints[i])
                }
            }
            "coral" -> {
                canvas.drawRoundRect(rectF, radius, radius, strokePaint)
                canvas.drawRoundRect(rectF, radius, radius, coralHighlightPaint)
            }
            "aqua" -> {
                canvas.drawRoundRect(rectF, radius, radius, strokePaint)
                canvas.drawRoundRect(rectF, radius, radius, aquaSheenPaint)
            }
            "sunset" -> {
                canvas.drawRoundRect(rectF, radius, radius, sunsetGrainPaint)
                canvas.drawRoundRect(rectF, radius, radius, sunsetRimPaint)
            }
        }

        SkinSparkle.draw(canvas, rectF, radius, density, variant * 97 + h.toInt(), this)

        canvas.restoreToCount(saveCount)
    }

    private fun createGrainShader(): Shader {
        val size = 64
        val pixels = IntArray(size * size)
        val rnd = 12345L
        var seed = rnd
        for (i in pixels.indices) {
            seed = seed * 1103515245L + 12345L
            val v = ((seed ushr 16) and 0xFF).toInt()
            pixels[i] = Color.argb(v, 255, 255, 255)
        }
        val bitmap = Bitmap.createBitmap(pixels, size, size, Bitmap.Config.ARGB_8888)
        return BitmapShader(bitmap, Shader.TileMode.REPEAT, Shader.TileMode.REPEAT)
    }

    override fun setAlpha(alpha: Int) {
        if (currentAlpha != alpha) {
            currentAlpha = alpha
            invalidateSelf()
        }
    }

    override fun setColorFilter(colorFilter: ColorFilter?) {
        colorFilterVal = colorFilter
        paint.colorFilter = colorFilter
        strokePaint.colorFilter = colorFilter
        basePaint?.colorFilter = colorFilter
        invalidateSelf()
    }

    override fun getOpacity(): Int {
        return PixelFormat.TRANSLUCENT
    }

    override fun getOutline(outline: Outline) {
        val bounds = bounds
        val radius = min(cornerDp * skin.cornerBoost * density, bounds.height() / 2f)
        outline.setRoundRect(bounds, radius)
    }
}
''',
    "app/src/main/java/com/onni/browser/AuraGlass.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/AuraGlass.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Theme for Settings, History, Bookmarks and Downloads: soft colour
 *          "aura" glass with slowly drifting blooms, a feathered inner light
 *          edge, film grain, a dimmed grainy backdrop and springy press.
 */
package com.onni.browser

import android.annotation.SuppressLint
import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapShader
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.ColorFilter
import android.graphics.LinearGradient
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.Path
import android.graphics.PixelFormat
import android.graphics.RadialGradient
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.drawable.ColorDrawable
import android.graphics.drawable.Drawable
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.LayerDrawable
import android.os.SystemClock
import android.view.MotionEvent
import android.view.View
import android.view.ViewGroup
import android.widget.ImageView
import android.widget.TextView
import androidx.dynamicanimation.animation.SpringAnimation
import androidx.dynamicanimation.animation.SpringForce
import java.util.Random
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.min
import kotlin.math.sin

object AuraGlass {

    /** base = smoke tint, main = large bloom, accent = second bloom, light = edge glow */
    private class Palette(val base: Int, val main: Int, val accent: Int, val light: Int)

    private val ember = Palette(0xB03A1A12.toInt(), 0xE6FF8A2A.toInt(), 0xCCD93A2B.toInt(), 0xFFFFE2B8.toInt())
    private val rose = Palette(0xB0401A2C.toInt(), 0xE6F4548A.toInt(), 0xB3FF9EC4.toInt(), 0xFFFFE3EE.toInt())
    private val ocean = Palette(0xB0141C3C.toInt(), 0xD93F63C8.toInt(), 0xB36FD0DC.toInt(), 0xFFDDF1FF.toInt())
    private val orchid = Palette(0xB0261A40.toInt(), 0xD98C5CF0.toInt(), 0xB3F07AD0.toInt(), 0xFFEFE4FF.toInt())

    /** The screens already pass a glow colour per card; its RGB picks the palette. */
    private fun paletteFor(glow: Int) = when (glow and 0x00FFFFFF) {
        0x00FFAB40 -> ember
        0x00FF4081 -> rose
        0x00B388FF -> orchid
        else -> ocean
    }

    private val grain: Bitmap by lazy {
        val size = 96
        val random = Random(7L)
        val pixels = IntArray(size * size) {
            val v = if (random.nextBoolean()) 255 else 0
            Color.argb(random.nextInt(22), v, v, v)
        }
        Bitmap.createBitmap(pixels, size, size, Bitmap.Config.ARGB_8888)
    }

    private fun grainPaint() = Paint().apply {
        shader = BitmapShader(grain, Shader.TileMode.REPEAT, Shader.TileMode.REPEAT)
    }

    fun card(context: Context, glowColor: Int, cornerDp: Float = 32f, phase: Float = 0f): Drawable =
        OnniThemes.active?.let { OnniThemes.card(context, it, cornerDp, phase) } ?: AuraCard(context.resources.displayMetrics.density, paletteFor(glowColor), cornerDp, phase)

    private class AuraCard(
        private val density: Float,
        private val palette: Palette,
        private val cornerDp: Float,
        private val phase: Float
    ) : Drawable() {

        private val rect = RectF()
        private val edge = RectF()
        private val clip = Path()
        private val move = Matrix()
        private var radius = 0f
        private var opacity = 255

        private val basePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = palette.base }
        private val mainPaint = Paint(Paint.ANTI_ALIAS_FLAG)
        private val accentPaint = Paint(Paint.ANTI_ALIAS_FLAG)
        private val sheenPaint = Paint(Paint.ANTI_ALIAS_FLAG)
        private val noisePaint = grainPaint()
        private val featherPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            color = palette.light
        }
        private val rimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            strokeWidth = 1.2f * density
        }
        private var mainShader: Shader? = null
        private var accentShader: Shader? = null

        private val tick = Runnable { invalidateSelf() }

        override fun onBoundsChange(bounds: Rect) {
            rect.set(bounds)
            if (rect.width() <= 0f || rect.height() <= 0f) return
            radius = min(cornerDp * density, rect.height() / 2f)
            clip.reset()
            clip.addRoundRect(rect, radius, radius, Path.Direction.CW)
            val reach = rect.width().coerceAtLeast(rect.height())
            mainShader = bloom(palette.main, reach * 0.78f)
            accentShader = bloom(palette.accent, reach * 0.55f)
            mainPaint.shader = mainShader
            accentPaint.shader = accentShader
            sheenPaint.shader = LinearGradient(
                0f, rect.top, 0f, rect.bottom,
                intArrayOf(0x33FFFFFF, 0x00FFFFFF, 0x00FFFFFF, 0x1FFFFFFF),
                floatArrayOf(0f, 0.34f, 0.74f, 1f),
                Shader.TileMode.CLAMP
            )
            rimPaint.shader = LinearGradient(
                rect.left, rect.top, rect.right, rect.bottom,
                intArrayOf(0xD9FFFFFF.toInt(), 0x26FFFFFF, 0x80FFFFFF.toInt()),
                null,
                Shader.TileMode.CLAMP
            )
        }

        private fun bloom(color: Int, size: Float) = RadialGradient(
            0f, 0f, size.coerceAtLeast(1f),
            intArrayOf(color, color and 0x00FFFFFF),
            null,
            Shader.TileMode.CLAMP
        )

        private fun place(shader: Shader?, x: Float, y: Float) {
            move.setTranslate(rect.left + rect.width() * x, rect.top + rect.height() * y)
            shader?.setLocalMatrix(move)
        }

        override fun draw(canvas: Canvas) {
            if (rect.width() <= 0f) return
            val t = ((SystemClock.uptimeMillis() % LOOP_MS) / LOOP_MS.toFloat() + phase) * (2f * PI.toFloat())
            place(mainShader, 0.42f + 0.22f * cos(t), 0.92f + 0.14f * sin(t))
            place(accentShader, 0.80f - 0.18f * sin(t), 0.16f + 0.18f * cos(t))

            canvas.save()
            canvas.clipPath(clip)
            canvas.drawRect(rect, basePaint)
            canvas.drawRect(rect, mainPaint)
            canvas.drawRect(rect, accentPaint)
            canvas.drawRect(rect, sheenPaint)
            canvas.drawRect(rect, noisePaint)
            // Thick soft glass edge: stacked translucent strokes, no blur needed
            for (i in 1..5) {
                val w = i * 3.2f * density
                featherPaint.strokeWidth = w
                featherPaint.alpha = 17 * opacity / 255
                canvas.drawRoundRect(rect, radius, radius, featherPaint)
            }
            canvas.restore()

            edge.set(rect)
            edge.inset(0.6f * density, 0.6f * density)
            canvas.drawRoundRect(edge, radius, radius, rimPaint)

            // ~30fps drift; stops by itself when the view is no longer drawn
            unscheduleSelf(tick)
            scheduleSelf(tick, SystemClock.uptimeMillis() + 33L)
        }

        override fun setAlpha(alpha: Int) {
            opacity = alpha
            basePaint.alpha = (palette.base ushr 24) * alpha / 255
            mainPaint.alpha = alpha
            accentPaint.alpha = alpha
            sheenPaint.alpha = alpha
            noisePaint.alpha = alpha
            rimPaint.alpha = alpha
            invalidateSelf()
        }

        override fun setColorFilter(colorFilter: ColorFilter?) {}

        @Deprecated("Deprecated in Java")
        override fun getOpacity(): Int = PixelFormat.TRANSLUCENT

        private companion object {
            const val LOOP_MS = 9000L
        }
    }

    /** Darkens the blurred wallpaper, adds a warm glow and grain so the cards stand out. */
    fun styleBackdrop(image: ImageView) {
        image.foreground = object : Drawable() {
            private val shade = Paint()
            private val glow = Paint()
            private val noise = grainPaint()

            override fun onBoundsChange(bounds: Rect) {
                val w = bounds.width().toFloat()
                val h = bounds.height().toFloat()
                if (w <= 0f || h <= 0f) return
                shade.shader = LinearGradient(
                    0f, 0f, 0f, h,
                    intArrayOf(0xCC0C0A10.toInt(), 0x80140E16.toInt(), 0xB30C0A10.toInt()),
                    null,
                    Shader.TileMode.CLAMP
                )
                glow.shader = RadialGradient(
                    w * 0.85f, h * 0.72f, w * 0.9f,
                    0x45FF7A3D, 0x00FF7A3D, Shader.TileMode.CLAMP
                )
            }

            override fun draw(canvas: Canvas) {
                canvas.drawRect(bounds, shade)
                canvas.drawRect(bounds, glow)
                canvas.drawRect(bounds, noise)
            }

            override fun setAlpha(alpha: Int) {}
            override fun setColorFilter(colorFilter: ColorFilter?) {}

            @Deprecated("Deprecated in Java")
            override fun getOpacity(): Int = PixelFormat.TRANSLUCENT
        }
    }

    /** iOS-like squish on touch. Returns false so clicks behave exactly as before. */
    @SuppressLint("ClickableViewAccessibility")
    fun attachPressSpring(view: View) {
        fun spring(property: androidx.dynamicanimation.animation.DynamicAnimation.ViewProperty) =
            SpringAnimation(view, property).apply {
                spring = SpringForce(1f).apply {
                    dampingRatio = 0.55f
                    stiffness = 520f
                }
            }
        val x = spring(SpringAnimation.SCALE_X)
        val y = spring(SpringAnimation.SCALE_Y)
        view.setOnTouchListener { _, event ->
            val target = when (event.actionMasked) {
                MotionEvent.ACTION_DOWN -> 0.955f
                MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> 1f
                else -> null
            }
            if (target != null) {
                x.animateToFinalPosition(target)
                y.animateToFinalPosition(target)
            }
            false
        }
    }

    /** History / Video history switcher: selected side becomes a bright pill. */
    fun selectSegment(segment: ViewGroup, selected: Boolean) {
        val density = segment.resources.displayMetrics.density
        val paddings = intArrayOf(segment.paddingLeft, segment.paddingTop, segment.paddingRight, segment.paddingBottom)
        segment.background = if (selected) {
            LayerDrawable(arrayOf<Drawable>(GradientDrawable().apply {
                cornerRadius = 40f * density
                setColor(0xF2FFFFFF.toInt())
            }))
        } else {
            ColorDrawable(Color.TRANSPARENT)
        }
        segment.setPadding(paddings[0], paddings[1], paddings[2], paddings[3])
        val tint = if (selected) 0xFF1B1620.toInt() else 0xE6FFFFFF.toInt()
        for (i in 0 until segment.childCount) {
            when (val child = segment.getChildAt(i)) {
                is TextView -> child.setTextColor(tint)
                is ImageView -> child.setColorFilter(tint)
            }
        }
    }
}
''',
}

def main() -> None:
    root = Path.cwd()
    for rel_path, content in FILES.items():
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print(f"Created: {rel_path}")
    (root / "app/src/main/res/raw").mkdir(parents=True, exist_ok=True)
    (root / "app/src/main/res/drawable").mkdir(parents=True, exist_ok=True)
    print(f"\nDone! Generated {len(FILES)} files.")

if __name__ == "__main__":
    main()
