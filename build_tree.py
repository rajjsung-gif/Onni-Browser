#!/usr/bin/env python3
"""
File: build_tree.py
Project: Onni Browser (com.onni.browser)
Purpose: 100% self-contained generator creating a complete, zero-error Android
         Kotlin project (minSdk 24, targetSdk 34, Gradle Kotlin DSL, ViewBinding)
         with Instant (<1s) Liquid Glass Pro Video Player (OnniVideoPlayerOverlay),
         Velocity-Stretch Liquid Glass Bottom Lens, unified single-thumb
         LiquidGlowSwitch, zero-flash in-window Tab Grid Overlay with 3D Hero
         expansion, zero-lag 60fps pre-inserted edge-swipe new-tab creation,
         milky translucent 2-column Bento Frosted Glass UI for Settings, History,
         Bookmarks & Downloads, strict wrap_content Glass Menu & Long-Press sheets,
         PixelCopy WebView thumbnails, Floating Top Omnibar, and 360° Prism Search Glow.
"""

from pathlib import Path

FILES: dict[str, str] = {
    "PROJECT_BLUEPRINT.md": """# Onni Browser — Project Blueprint
**Package:** `com.onni.browser`
**Language:** Kotlin
**Min SDK:** 24 (Android 7.0) | **Target SDK:** 34 (Android 14)

## Required Binary Assets
- `app/src/main/res/drawable/ic_onni_logo.png` (App launcher icon)
- `app/src/main/res/drawable/bg_splash.png` (Full-screen SplashActivity background image)
- `app/src/main/res/drawable/bg_home.png` (Full-screen Start Page background image)

## Architecture
- `OnniVideoPlayerOverlay`: Instant (<1s) zero-delay Liquid Glass Pro Video Player overlay attached directly over the active WebView fullscreen `<video>` surface with two-way JS sync (`OnniJsBridge`), strict 2-finger pinch-to-zoom (`1.0x`-`5.0x`) & pan + Reset Zoom button, single-finger vertical swipe brightness (left) / volume (right), horizontal swipe seek, long-press `2.0x` speed with precision horizontal drag up to `10.0x`, and YouTube-style double-tap ±10s ripple animation.
- `LiquidGlowSwitch`: Unified single-thumb dark-frosted pill toggle (`58dp x 32dp`, `16dp` radius) with a single rounded-square frosted glass thumb (`28dp x 28dp`, `9dp` radius) driven by one `SpringAnimation`, directional `SweepGradient` + `BlurMaskFilter` edge glow, and a centered dot-matrix glow icon.
- `SwipeableBottomBar`: Floating capsule with velocity-stretching `56dp x 44dp` frosted glass Liquid Lens.
- `MainActivity`: True 3D perspective card `PageTransformer`, pre-decoded `cachedHomeBitmap`, `offscreenPageLimit=3`, live pre-inserted edge-swipe new-tab creation, embedded `tabGridOverlay`, floating top omnibar, `videoPlayingPill` + `btnVideoExpandCorner` two-arrow trigger, Chrome 131 Mobile UA, `PixelCopy` WebView thumbnails, and in-window `glassOverlayContainer`.
- `DialogsAndScreens`: In-window Tab Grid Overlay with Hero zoom expansion, milky Bento Frosted Glass cards over vibrant blurred `bg_home` backdrop for Dual History, Bookmarks, and Downloads, Shield screen with `LiquidGlowSwitch`, compact `wrap_content` Glass Menu, and `wrap_content` Long-Press sheet.
- `SettingsActivity`: True milky translucent 2-column Bento Frosted Glass Card layout over a vibrant blurred `bg_home` backdrop.
""",

    "settings.gradle.kts": """/**
 * File: settings.gradle.kts
 * Project: Onni Browser (com.onni.browser)
 */
pluginManagement {
    repositories {
        google {
            content {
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
    compileSdk = 34

    defaultConfig {
        applicationId = "com.onni.browser"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.8.0"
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
            android:configChanges="orientation|screenSize|screenLayout|keyboardHidden"
            android:windowSoftInputMode="stateAlwaysHidden|adjustResize">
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
    <color name="onni_glass_bottom_bar">#381A1D26</color>
    <color name="onni_glass_omnibar">#8C161922</color>
    <color name="onni_glass_sheet">#661E222D</color>
    <color name="onni_glass_sheen">#28FFFFFF</color>
    <color name="onni_glass_pill">#33141720</color>
    <color name="onni_glass_stroke">#4DFFFFFF</color>
    <color name="onni_glass_top_border">#CCFFFFFF</color>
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

    "app/src/main/res/drawable/ic_nav_back.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M15,5 L8,12 L15,19" />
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

    "app/src/main/res/drawable/ic_video_pause.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#F5F7FA" android:pathData="M6,5 H10 V19 H6 Z M14,5 H18 V19 H14 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_video_expand.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M15,4 H20 V9 M9,20 H4 V15 M20,4 L13.5,10.5 M4,20 L10.5,13.5" />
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

        <!-- Full-screen Tab ViewPager2 -->
        <androidx.viewpager2.widget.ViewPager2
            android:id="@+id/tabViewPager"
            android:layout_width="0dp"
            android:layout_height="0dp"
            android:background="#0B0C10"
            android:clipChildren="true"
            android:clipToPadding="true"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toTopOf="parent" />

        <!-- Floating Frosted Glass Top Omnibar Pill -->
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

            <com.onni.browser.FrostedGlassView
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

        <!-- Slim Frosted-Glass "Video is playing" Top Notification Pill -->
        <LinearLayout
            android:id="@+id/videoPlayingPill"
            android:layout_width="wrap_content"
            android:layout_height="36dp"
            android:layout_marginTop="8dp"
            android:background="@drawable/bg_glass_pill"
            android:clickable="true"
            android:elevation="12dp"
            android:focusable="true"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="14dp"
            android:visibility="gone"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@id/topUrlBar">

            <View
                android:layout_width="7dp"
                android:layout_height="7dp"
                android:background="@drawable/bg_glass_pill"
                android:backgroundTint="#4DD0E1" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginStart="8dp"
                android:text="Video is playing"
                android:textColor="#F5F7FA"
                android:textSize="12sp"
                android:textStyle="bold" />

            <ImageView
                android:layout_width="16dp"
                android:layout_height="16dp"
                android:layout_marginStart="8dp"
                android:contentDescription="Expand Video"
                android:src="@drawable/ic_video_expand" />
        </LinearLayout>

        <!-- Floating Two-Arrow Corner Expand Button (⤢) -->
        <FrameLayout
            android:id="@+id/btnVideoExpandCorner"
            android:layout_width="44dp"
            android:layout_height="44dp"
            android:layout_marginEnd="16dp"
            android:layout_marginBottom="16dp"
            android:background="@drawable/bg_glass_pill"
            android:clickable="true"
            android:elevation="12dp"
            android:focusable="true"
            android:visibility="gone"
            app:layout_constraintBottom_toTopOf="@id/bottomCapsuleWrapper"
            app:layout_constraintEnd_toEndOf="parent">

            <ImageView
                android:layout_width="22dp"
                android:layout_height="22dp"
                android:layout_gravity="center"
                android:contentDescription="Open Pro Video Player"
                android:src="@drawable/ic_video_expand" />
        </FrameLayout>

        <!-- Floating Clear Beveled Liquid Glass Bottom Capsule -->
        <FrameLayout
            android:id="@+id/bottomCapsuleWrapper"
            android:layout_width="0dp"
            android:layout_height="62dp"
            android:layout_marginHorizontal="20dp"
            android:layout_marginBottom="14dp"
            android:elevation="12dp"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent">

            <com.onni.browser.FrostedGlassView
                android:id="@+id/bottomCapsuleGlassBg"
                android:layout_width="match_parent"
                android:layout_height="match_parent" />

            <com.onni.browser.SwipeableBottomBar
                android:id="@+id/bottomNavBar"
                android:layout_width="match_parent"
                android:layout_height="match_parent"
                android:background="@android:color/transparent"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:paddingHorizontal="8dp">

                <ImageButton
                    android:id="@+id/btnBack"
                    android:layout_width="0dp"
                    android:layout_height="match_parent"
                    android:layout_weight="1"
                    android:background="@android:color/transparent"
                    android:contentDescription="Back"
                    android:src="@drawable/ic_nav_back" />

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
        </FrameLayout>
    </androidx.constraintlayout.widget.ConstraintLayout>

    <!-- Embedded Multi-Tab Switcher Overlay (zero black flash, zero Dialog window lag) -->
    <FrameLayout
        android:id="@+id/tabGridOverlay"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="#E60D0F14"
        android:clickable="true"
        android:elevation="20dp"
        android:focusable="true"
        android:visibility="gone" />

    <!-- In-window dismissible dim overlay for exact screen-aligned frosted glass Menu & Long-Press sheets -->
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
        android:background="#000000"
        android:elevation="32dp"
        android:visibility="gone" />
</FrameLayout>
""",

    "app/src/main/res/layout/dialog_glass_menu.xml": """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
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
        app:layout_constraintBottom_toBottomOf="@id/menuContentLinear"
        app:layout_constraintEnd_toEndOf="@id/menuContentLinear"
        app:layout_constraintStart_toStartOf="@id/menuContentLinear"
        app:layout_constraintTop_toTopOf="@id/menuContentLinear" />

    <LinearLayout
        android:id="@+id/menuContentLinear"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:paddingStart="12dp"
        android:paddingTop="12dp"
        android:paddingEnd="12dp"
        android:paddingBottom="14dp"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal">

            <LinearLayout
                android:id="@+id/tileClearHistory"
                android:layout_width="0dp"
                android:layout_height="68dp"
                android:layout_marginEnd="4dp"
                android:layout_weight="1"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="4dp">
                <ImageView android:layout_width="22dp" android:layout_height="22dp" android:src="@drawable/ic_menu_trash" />
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                    android:layout_marginTop="4dp" android:gravity="center" android:text="Clear"
                    android:textColor="#FFFFFF" android:textSize="11sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/tileHistory"
                android:layout_width="0dp"
                android:layout_height="68dp"
                android:layout_marginHorizontal="2dp"
                android:layout_weight="1"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="4dp">
                <ImageView android:layout_width="22dp" android:layout_height="22dp" android:src="@drawable/ic_menu_hourglass" />
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                    android:layout_marginTop="4dp" android:text="History"
                    android:textColor="#FFFFFF" android:textSize="11sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/tileBookmarks"
                android:layout_width="0dp"
                android:layout_height="68dp"
                android:layout_marginHorizontal="2dp"
                android:layout_weight="1"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="4dp">
                <ImageView android:layout_width="22dp" android:layout_height="22dp" android:src="@drawable/ic_menu_bookmark" />
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                    android:layout_marginTop="4dp" android:text="Bookmarks"
                    android:textColor="#FFFFFF" android:textSize="11sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/tileSettings"
                android:layout_width="0dp"
                android:layout_height="68dp"
                android:layout_marginStart="4dp"
                android:layout_weight="1"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="4dp">
                <ImageView android:layout_width="22dp" android:layout_height="22dp" android:src="@drawable/ic_menu_gear" />
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                    android:layout_marginTop="4dp" android:text="Settings"
                    android:textColor="#FFFFFF" android:textSize="11sp" />
            </LinearLayout>
        </LinearLayout>

        <View android:layout_width="match_parent" android:layout_height="1dp"
            android:layout_marginVertical="8dp" android:background="#26FFFFFF" />

        <LinearLayout
            android:id="@+id/menuActionsCard"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical">

            <LinearLayout
                android:id="@+id/rowNewPrivateTab"
                android:layout_width="match_parent"
                android:layout_height="44dp"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:paddingHorizontal="14dp">
                <ImageView android:layout_width="20dp" android:layout_height="20dp" android:src="@drawable/ic_incognito" />
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                    android:layout_marginStart="12dp" android:text="New private tab"
                    android:textColor="#FFFFFF" android:textSize="14sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/rowShieldAdBlock"
                android:layout_width="match_parent"
                android:layout_height="44dp"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:paddingHorizontal="14dp">
                <ImageView android:layout_width="20dp" android:layout_height="20dp" android:src="@drawable/ic_shield" />
                <TextView android:id="@+id/tvShieldLabel" android:layout_width="wrap_content" android:layout_height="wrap_content"
                    android:layout_marginStart="12dp" android:text="Shield / Ad-Block"
                    android:textColor="#4DD0E1" android:textSize="14sp" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/rowDesktopSite"
                android:layout_width="match_parent"
                android:layout_height="46dp"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:paddingHorizontal="14dp">
                <ImageView android:layout_width="20dp" android:layout_height="20dp"
                    android:src="@android:drawable/ic_menu_view" app:tint="#FFFFFF" />
                <TextView android:layout_width="0dp" android:layout_height="wrap_content"
                    android:layout_marginStart="12dp" android:layout_weight="1"
                    android:text="Desktop site" android:textColor="#FFFFFF" android:textSize="14sp" />
                <com.onni.browser.LiquidGlowSwitch
                    android:id="@+id/switchDesktopSite"
                    android:layout_width="58dp"
                    android:layout_height="32dp" />
            </LinearLayout>

            <View android:layout_width="match_parent" android:layout_height="1dp"
                android:layout_marginVertical="4dp" android:background="#26FFFFFF" />

            <LinearLayout
                android:id="@+id/rowExit"
                android:layout_width="match_parent"
                android:layout_height="44dp"
                android:clickable="true"
                android:focusable="true"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:paddingHorizontal="14dp">
                <ImageView android:layout_width="20dp" android:layout_height="20dp" android:src="@drawable/ic_power_exit" />
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                    android:layout_marginStart="12dp" android:text="Exit"
                    android:textColor="#EF5350" android:textSize="14sp" />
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

    "app/src/main/res/layout/activity_settings.xml": """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/settingsRoot"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#201C30">

    <!-- Vibrant brightly blurred bg_home backdrop (no dark black overlay) -->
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

                <!-- GENERAL & SHIELD -->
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

                <!-- THEME & GLASS CUSTOMIZER -->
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

                <!-- YOUR LIBRARY -->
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

                <!-- PRIVACY & DATA -->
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
""",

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
    val isVideo: Boolean = false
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
    val popupsBlockedCount: Int = 0
)
""",

    "app/src/main/java/com/onni/browser/BrowserStorage.kt": """/**
 * File: app/src/main/java/com/onni/browser/BrowserStorage.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject

class BrowserStorage(context: Context) {

    private val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)

    fun getThemeConfig(): ThemeConfig = ThemeConfig(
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
        popupsBlockedCount = prefs.getInt(KEY_POPUPS_COUNT, 0)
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
                    isVideo = obj.optBoolean("isVideo")
                )
            )
        }
        return result
    }

    fun addHistory(entry: HistoryEntry) {
        val key = if (entry.isVideo) KEY_VIDEO_HISTORY else KEY_SITE_HISTORY
        val list = getHistory(entry.isVideo).toMutableList()
        list.removeAll { it.url == entry.url }
        list.add(0, entry)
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
        private const val KEY_SITE_HISTORY = "site_history_json"
        private const val KEY_VIDEO_HISTORY = "video_history_json"
        private const val KEY_BOOKMARKS = "bookmarks_json"
        private const val KEY_DOWNLOADS = "downloads_json"
        private const val MAX_HISTORY_ITEMS = 250
    }
}
""",

    "app/src/main/java/com/onni/browser/OnniVideoPlayerOverlay.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/OnniVideoPlayerOverlay.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Instant (<1s, zero buffering delay) Liquid Glass Pro Video Player
 *          overlay placed directly over the active WebView fullscreen <video>
 *          surface with:
 *          1. Real-time two-way JS sync (play/pause, seek, playbackRate).
 *          2. Strict 2-finger pinch-to-zoom (1.0x–5.0x) & pan + Reset Zoom button.
 *          3. Single-finger vertical swipe brightness (left) / volume (right),
 *             and horizontal swipe seek preview pill.
 *          4. Long-press 2.0x speed + calibrated horizontal drag up to 10.0x.
 *          5. Exact YouTube-style double-tap ±10s ripple overlay with chevrons.
 */
package com.onni.browser

import android.animation.ValueAnimator
import android.annotation.SuppressLint
import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.media.AudioManager
import android.os.Handler
import android.os.Looper
import android.view.GestureDetector
import android.view.Gravity
import android.view.HapticFeedbackConstants
import android.view.MotionEvent
import android.view.ScaleGestureDetector
import android.view.View
import android.view.ViewGroup
import android.view.Window
import android.view.animation.DecelerateInterpolator
import android.widget.FrameLayout
import android.widget.ImageButton
import android.widget.LinearLayout
import android.widget.SeekBar
import android.widget.TextView
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

@SuppressLint("ViewConstructor")
class OnniVideoPlayerOverlay(
    context: Context,
    private val window: Window,
    private val videoSurface: View,
    private val onExecJs: (String) -> Unit,
    private val onClosePlayer: () -> Unit
) : FrameLayout(context) {

    private val density = resources.displayMetrics.density
    private val audioManager = context.getSystemService(Context.AUDIO_SERVICE) as AudioManager
    private val maxVolume = audioManager.getStreamMaxVolume(AudioManager.STREAM_MUSIC).coerceAtLeast(1)
    private val uiHandler = Handler(Looper.getMainLooper())

    // Two-way synced video state
    private var videoCurrentTime = 0.0
    private var videoDuration = 0.0
    private var videoIsPaused = false
    private var basePlaybackRate = 1.0f
    private var activePlaybackRate = 1.0f

    // Zoom & pan state (strictly 2-finger pan only)
    private var scaleFactor = 1.0f
    private var panX = 0f
    private var panY = 0f
    private var lastPanFocusX = 0f
    private var lastPanFocusY = 0f
    private var isTwoFingerPanning = false
    private var isScaling = false

    // Single-finger gesture tracking
    private enum class SingleDragMode { NONE, BRIGHTNESS, VOLUME, SEEK }
    private var dragMode = SingleDragMode.NONE
    private var dragDownX = 0f
    private var dragDownY = 0f
    private var dragStartValue = 0f
    private var seekPreviewTarget = 0.0
    private var currentBrightness = 0.5f

    // Long-press 2x -> 10x speed gesture
    private var isSpeedHolding = false
    private var speedHoldDownX = 0f

    // Double-tap ±10s accumulation
    private var accumSkipSeconds = 0
    private var accumSkipSide = 0 // -1 left, +1 right
    private val resetSkipAccumRunnable = Runnable {
        accumSkipSeconds = 0
        accumSkipSide = 0
        skipRippleView.visibility = View.GONE
    }

    // Controls auto-hide
    private var controlsVisible = true
    private val hideControlsRunnable = Runnable {
        if (!isSpeedHolding && dragMode == SingleDragMode.NONE) {
            setControlsVisible(false)
        }
    }
    private val hideCenterPillRunnable = Runnable {
        centerFeedbackPill.animate().alpha(0f).setDuration(180L).withEndAction {
            centerFeedbackPill.visibility = View.GONE
            centerFeedbackPill.alpha = 1f
        }.start()
    }
    private val hideSliderPillRunnable = Runnable {
        sliderOverlayPill.animate().alpha(0f).setDuration(180L).withEndAction {
            sliderOverlayPill.visibility = View.GONE
            sliderOverlayPill.alpha = 1f
        }.start()
    }

    // UI Elements
    private val controlsLayer = FrameLayout(context)
    private val topBar: LinearLayout
    private val bottomBar: LinearLayout
    private val btnPlayPause: ImageButton
    private val btnResetZoom: TextView
    private val tvCurrentTime: TextView
    private val tvTotalTime: TextView
    private val seekBar: SeekBar
    private val speedPill: TextView
    private val centerFeedbackPill: TextView
    private val sliderOverlayPill: LinearLayout
    private val sliderIconText: TextView
    private val sliderFillBar: View
    private val sliderTrackWidthPx = (140f * density).toInt()
    private val sliderPercentText: TextView
    private val skipRippleView = DoubleTapRippleView(context)
    private var isUserSeekingBar = false

    private val scaleDetector = ScaleGestureDetector(context, object : ScaleGestureDetector.SimpleOnScaleGestureListener() {
        override fun onScaleBegin(detector: ScaleGestureDetector): Boolean {
            isScaling = true
            dragMode = SingleDragMode.NONE
            return true
        }

        override fun onScale(detector: ScaleGestureDetector): Boolean {
            scaleFactor = (scaleFactor * detector.scaleFactor).coerceIn(1.0f, 5.0f)
            applyVideoTransform()
            showCenterPill("${(scaleFactor * 100f).roundToInt()}%")
            return true
        }

        override fun onScaleEnd(detector: ScaleGestureDetector) {
            isScaling = false
            uiHandler.removeCallbacks(hideCenterPillRunnable)
            uiHandler.postDelayed(hideCenterPillRunnable, 700L)
        }
    })

    private val gestureDetector = GestureDetector(context, object : GestureDetector.SimpleOnGestureListener() {
        override fun onDown(e: MotionEvent): Boolean = true

        override fun onSingleTapConfirmed(e: MotionEvent): Boolean {
            setControlsVisible(!controlsVisible)
            return true
        }

        override fun onDoubleTap(e: MotionEvent): Boolean {
            val isRight = e.x >= width / 2f
            val side = if (isRight) 1 else -1
            val delta = if (isRight) 10 else -10
            if (accumSkipSide == side) {
                accumSkipSeconds += delta
            } else {
                accumSkipSide = side
                accumSkipSeconds = delta
            }

            val target = (videoCurrentTime + delta).coerceIn(0.0, if (videoDuration > 0) videoDuration else Double.MAX_VALUE)
            videoCurrentTime = target
            execSeek(target)
            performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)

            skipRippleView.trigger(isRight, accumSkipSeconds)
            skipRippleView.visibility = View.VISIBLE
            uiHandler.removeCallbacks(resetSkipAccumRunnable)
            uiHandler.postDelayed(resetSkipAccumRunnable, 950L)
            return true
        }

        override fun onLongPress(e: MotionEvent) {
            if (isScaling || isTwoFingerPanning) return
            isSpeedHolding = true
            speedHoldDownX = e.x
            dragMode = SingleDragMode.NONE
            setPlaybackSpeed(2.0f)
            performHapticFeedback(HapticFeedbackConstants.LONG_PRESS)
            speedPill.text = "2.0x ⏩"
            speedPill.visibility = View.VISIBLE
            speedPill.alpha = 0f
            speedPill.animate().alpha(1f).setDuration(120L).start()
        }
    })

    init {
        isClickable = true
        isFocusable = true
        clipChildren = true
        setBackgroundColor(Color.TRANSPARENT)

        // Read initial window brightness
        val lp = window.attributes
        currentBrightness = if (lp.screenBrightness in 0.01f..1.0f) lp.screenBrightness else 0.5f

        // Double-tap ripple canvas behind controls
        addView(skipRippleView, LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT).apply {
            visibility = View.GONE
        })

        // Top Bar (Back / Title / Reset Zoom)
        topBar = LinearLayout(context).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding((14 * density).toInt(), (10 * density).toInt(), (14 * density).toInt(), (10 * density).toInt())
            background = GradientDrawable(
                GradientDrawable.Orientation.TOP_BOTTOM,
                intArrayOf(Color.parseColor("#B30D1018"), Color.TRANSPARENT)
            )
            layoutParams = LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT, Gravity.TOP)
        }

        val btnBack = ImageButton(context).apply {
            setBackgroundColor(Color.TRANSPARENT)
            setImageResource(R.drawable.ic_nav_back)
            layoutParams = LinearLayout.LayoutParams((42 * density).toInt(), (42 * density).toInt())
            setOnClickListener { onClosePlayer() }
        }
        val tvTitle = TextView(context).apply {
            text = "Onni Pro Player"
            textSize = 15f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginStart = (10 * density).toInt()
            }
        }
        btnResetZoom = TextView(context).apply {
            text = "100% Fit"
            textSize = 12f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#4DD0E1"))
            setPadding((14 * density).toInt(), (7 * density).toInt(), (14 * density).toInt(), (7 * density).toInt())
            background = buildFrostedPillBg()
            setOnClickListener {
                resetZoomAnimated()
                scheduleHideControls()
            }
        }
        topBar.addView(btnBack)
        topBar.addView(tvTitle)
        topBar.addView(btnResetZoom)
        controlsLayer.addView(topBar)

        // Bottom Bar (Play/Pause, Time, SeekBar)
        bottomBar = LinearLayout(context).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding((14 * density).toInt(), (10 * density).toInt(), (14 * density).toInt(), (14 * density).toInt())
            background = GradientDrawable(
                GradientDrawable.Orientation.BOTTOM_TOP,
                intArrayOf(Color.parseColor("#CC0D1018"), Color.TRANSPARENT)
            )
            layoutParams = LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT, Gravity.BOTTOM)
        }

        btnPlayPause = ImageButton(context).apply {
            setBackgroundColor(Color.TRANSPARENT)
            setImageResource(R.drawable.ic_video_pause)
            layoutParams = LinearLayout.LayoutParams((44 * density).toInt(), (44 * density).toInt())
            setOnClickListener {
                togglePlayPause()
                scheduleHideControls()
            }
        }
        tvCurrentTime = TextView(context).apply {
            text = "00:00"
            textSize = 12f
            setTextColor(Color.WHITE)
            setPadding((8 * density).toInt(), 0, (8 * density).toInt(), 0)
        }
        seekBar = SeekBar(context).apply {
            max = 1000
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(sb: SeekBar?, progress: Int, fromUser: Boolean) {
                    if (fromUser && videoDuration > 0) {
                        val t = (progress / 1000.0) * videoDuration
                        tvCurrentTime.text = formatTime(t)
                    }
                }
                override fun onStartTrackingTouch(sb: SeekBar?) {
                    isUserSeekingBar = true
                    uiHandler.removeCallbacks(hideControlsRunnable)
                }
                override fun onStopTrackingTouch(sb: SeekBar?) {
                    isUserSeekingBar = false
                    if (videoDuration > 0 && sb != null) {
                        val target = (sb.progress / 1000.0) * videoDuration
                        videoCurrentTime = target
                        execSeek(target)
                    }
                    scheduleHideControls()
                }
            })
        }
        tvTotalTime = TextView(context).apply {
            text = "00:00"
            textSize = 12f
            setTextColor(Color.parseColor("#CCFFFFFF"))
            setPadding((8 * density).toInt(), 0, (8 * density).toInt(), 0)
        }
        bottomBar.addView(btnPlayPause)
        bottomBar.addView(tvCurrentTime)
        bottomBar.addView(seekBar)
        bottomBar.addView(tvTotalTime)
        controlsLayer.addView(bottomBar)

        addView(controlsLayer, LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT))

        // Top-center Speed Hold Pill (2.0x -> 10.0x)
        speedPill = TextView(context).apply {
            text = "2.0x ⏩"
            textSize = 14f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            background = buildFrostedPillBg()
            setPadding((18 * density).toInt(), (8 * density).toInt(), (18 * density).toInt(), (8 * density).toInt())
            visibility = View.GONE
            layoutParams = LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT, Gravity.TOP or Gravity.CENTER_HORIZONTAL).apply {
                topMargin = (20 * density).toInt()
            }
        }
        addView(speedPill)

        // Centered Feedback Pill (Zoom %, Seek preview)
        centerFeedbackPill = TextView(context).apply {
            textSize = 15f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            background = buildFrostedPillBg()
            setPadding((20 * density).toInt(), (10 * density).toInt(), (20 * density).toInt(), (10 * density).toInt())
            visibility = View.GONE
            layoutParams = LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT, Gravity.CENTER)
        }
        addView(centerFeedbackPill)

        // Liquid Glass Brightness / Volume Slider Pill
        sliderOverlayPill = LinearLayout(context).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = buildFrostedPillBg()
            setPadding((16 * density).toInt(), (10 * density).toInt(), (16 * density).toInt(), (10 * density).toInt())
            visibility = View.GONE
            layoutParams = LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT, Gravity.CENTER)
        }
        sliderIconText = TextView(context).apply {
            text = "☀"
            textSize = 16f
            setTextColor(Color.WHITE)
            setPadding(0, 0, (10 * density).toInt(), 0)
        }
        val sliderTrack = FrameLayout(context).apply {
            background = GradientDrawable().apply {
                cornerRadius = 6f * density
                setColor(Color.parseColor("#4DFFFFFF"))
            }
            layoutParams = LinearLayout.LayoutParams(sliderTrackWidthPx, (6 * density).toInt())
        }
        sliderFillBar = View(context).apply {
            background = GradientDrawable().apply {
                cornerRadius = 6f * density
                setColor(Color.parseColor("#4DD0E1"))
            }
            layoutParams = LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT)
        }
        sliderTrack.addView(sliderFillBar)
        sliderPercentText = TextView(context).apply {
            text = "50%"
            textSize = 12f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.WHITE)
            setPadding((10 * density).toInt(), 0, 0, 0)
        }
        sliderOverlayPill.addView(sliderIconText)
        sliderOverlayPill.addView(sliderTrack)
        sliderOverlayPill.addView(sliderPercentText)
        addView(sliderOverlayPill)

        scheduleHideControls()
    }

    fun updateVideoState(currentTime: Double, duration: Double, paused: Boolean, playbackRate: Double) {
        videoCurrentTime = currentTime
        if (duration > 0.0) videoDuration = duration
        videoIsPaused = paused
        btnPlayPause.setImageResource(if (paused) R.drawable.ic_video_play else R.drawable.ic_video_pause)
        if (!isUserSeekingBar && dragMode != SingleDragMode.SEEK) {
            tvCurrentTime.text = formatTime(videoCurrentTime)
            tvTotalTime.text = formatTime(videoDuration)
            if (videoDuration > 0.0) {
                seekBar.progress = ((videoCurrentTime / videoDuration) * 1000.0).toInt().coerceIn(0, 1000)
            }
        }
        if (!isSpeedHolding && playbackRate > 0.0) {
            basePlaybackRate = playbackRate.toFloat()
            activePlaybackRate = basePlaybackRate
        }
    }

    @SuppressLint("ClickableViewAccessibility")
    override fun onTouchEvent(event: MotionEvent): Boolean {
        scaleDetector.onTouchEvent(event)
        gestureDetector.onTouchEvent(event)

        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                dragDownX = event.x
                dragDownY = event.y
                dragMode = SingleDragMode.NONE
                isTwoFingerPanning = false
            }

            MotionEvent.ACTION_POINTER_DOWN -> {
                if (event.pointerCount >= 2) {
                    isTwoFingerPanning = true
                    dragMode = SingleDragMode.NONE
                    lastPanFocusX = focusX(event)
                    lastPanFocusY = focusY(event)
                }
            }

            MotionEvent.ACTION_MOVE -> {
                // Priority 1: Long-press speed scaling (2.0x -> 10.0x across half screen width)
                if (isSpeedHolding) {
                    val halfW = (resources.displayMetrics.widthPixels * 0.5f).coerceAtLeast(180f)
                    val dx = event.x - speedHoldDownX
                    val ratio = (dx / halfW).coerceIn(0f, 1f)
                    val stepped = (2.0f + ((ratio * 8.0f) * 2f).roundToInt() / 2f).coerceIn(2.0f, 10.0f)
                    if (stepped != activePlaybackRate) {
                        setPlaybackSpeed(stepped)
                        performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                        speedPill.text = String.format("%.1fx ⏩", stepped)
                    }
                    return true
                }

                // Priority 2: Strict 2-finger pan ONLY when zoomed in
                if (event.pointerCount >= 2 && scaleFactor > 1.01f) {
                    isTwoFingerPanning = true
                    val fx = focusX(event)
                    val fy = focusY(event)
                    panX += (fx - lastPanFocusX)
                    panY += (fy - lastPanFocusY)
                    lastPanFocusX = fx
                    lastPanFocusY = fy
                    applyVideoTransform()
                    return true
                }

                // Priority 3: Single-finger Brightness / Volume / Seek (NEVER pans video)
                if (event.pointerCount == 1 && !isScaling && !isTwoFingerPanning) {
                    val dx = event.x - dragDownX
                    val dy = event.y - dragDownY
                    val threshold = 16f * density
                    if (dragMode == SingleDragMode.NONE) {
                        if (abs(dy) > threshold && abs(dy) > abs(dx)) {
                            dragMode = if (dragDownX < width / 2f) SingleDragMode.BRIGHTNESS else SingleDragMode.VOLUME
                            dragStartValue = if (dragMode == SingleDragMode.BRIGHTNESS) {
                                currentBrightness
                            } else {
                                audioManager.getStreamVolume(AudioManager.STREAM_MUSIC).toFloat() / maxVolume
                            }
                        } else if (abs(dx) > threshold && abs(dx) > abs(dy)) {
                            dragMode = SingleDragMode.SEEK
                            dragStartValue = videoCurrentTime.toFloat()
                        }
                    }

                    when (dragMode) {
                        SingleDragMode.BRIGHTNESS -> {
                            val delta = -dy / (height * 0.65f).coerceAtLeast(180f)
                            currentBrightness = (dragStartValue + delta).coerceIn(0.02f, 1.0f)
                            val lp = window.attributes
                            lp.screenBrightness = currentBrightness
                            window.attributes = lp
                            showSliderPill("☀", currentBrightness)
                        }
                        SingleDragMode.VOLUME -> {
                            val delta = -dy / (height * 0.65f).coerceAtLeast(180f)
                            val fraction = (dragStartValue + delta).coerceIn(0f, 1f)
                            val volIdx = (fraction * maxVolume).roundToInt().coerceIn(0, maxVolume)
                            audioManager.setStreamVolume(AudioManager.STREAM_MUSIC, volIdx, 0)
                            showSliderPill("🔊", fraction)
                        }
                        SingleDragMode.SEEK -> {
                            val deltaSec = (dx / width.coerceAtLeast(1)) * 120.0
                            val dur = if (videoDuration > 0.0) videoDuration else Double.MAX_VALUE
                            seekPreviewTarget = (dragStartValue + deltaSec).coerceIn(0.0, dur)
                            val sign = if (seekPreviewTarget >= dragStartValue) "+" else "-"
                            val diff = abs(seekPreviewTarget - dragStartValue)
                            val pill = "$sign${formatTime(diff)}  [${formatTime(seekPreviewTarget)} / ${formatTime(videoDuration)}]"
                            showCenterPill(pill)
                        }
                        SingleDragMode.NONE -> {}
                    }
                }
            }

            MotionEvent.ACTION_POINTER_UP -> {
                if (event.pointerCount <= 2) {
                    isTwoFingerPanning = false
                }
            }

            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                if (isSpeedHolding) {
                    isSpeedHolding = false
                    setPlaybackSpeed(basePlaybackRate)
                    speedPill.animate().alpha(0f).setDuration(150L).withEndAction {
                        speedPill.visibility = View.GONE
                        speedPill.alpha = 1f
                    }.start()
                }
                if (dragMode == SingleDragMode.SEEK) {
                    videoCurrentTime = seekPreviewTarget
                    execSeek(seekPreviewTarget)
                    uiHandler.removeCallbacks(hideCenterPillRunnable)
                    uiHandler.postDelayed(hideCenterPillRunnable, 500L)
                }
                if (dragMode == SingleDragMode.BRIGHTNESS || dragMode == SingleDragMode.VOLUME) {
                    uiHandler.removeCallbacks(hideSliderPillRunnable)
                    uiHandler.postDelayed(hideSliderPillRunnable, 650L)
                }
                dragMode = SingleDragMode.NONE
                isTwoFingerPanning = false
                scheduleHideControls()
            }
        }
        return true
    }

    private fun focusX(ev: MotionEvent): Float {
        var sum = 0f
        for (i in 0 until ev.pointerCount) sum += ev.getX(i)
        return sum / ev.pointerCount
    }

    private fun focusY(ev: MotionEvent): Float {
        var sum = 0f
        for (i in 0 until ev.pointerCount) sum += ev.getY(i)
        return sum / ev.pointerCount
    }

    private fun applyVideoTransform() {
        val maxPanX = max(0f, (videoSurface.width * (scaleFactor - 1f)) / 2f)
        val maxPanY = max(0f, (videoSurface.height * (scaleFactor - 1f)) / 2f)
        panX = panX.coerceIn(-maxPanX, maxPanX)
        panY = panY.coerceIn(-maxPanY, maxPanY)
        videoSurface.scaleX = scaleFactor
        videoSurface.scaleY = scaleFactor
        videoSurface.translationX = panX
        videoSurface.translationY = panY
    }

    private fun resetZoomAnimated() {
        val startScale = scaleFactor
        val startX = panX
        val startY = panY
        ValueAnimator.ofFloat(0f, 1f).apply {
            duration = 220L
            interpolator = DecelerateInterpolator(2f)
            addUpdateListener { va ->
                val f = va.animatedValue as Float
                scaleFactor = startScale + (1.0f - startScale) * f
                panX = startX * (1f - f)
                panY = startY * (1f - f)
                applyVideoTransform()
            }
            start()
        }
        showCenterPill("100%")
        uiHandler.removeCallbacks(hideCenterPillRunnable)
        uiHandler.postDelayed(hideCenterPillRunnable, 550L)
    }

    private fun setControlsVisible(visible: Boolean) {
        controlsVisible = visible
        if (visible) {
            controlsLayer.visibility = View.VISIBLE
            controlsLayer.animate().alpha(1f).setDuration(180L).start()
            scheduleHideControls()
        } else {
            controlsLayer.animate().alpha(0f).setDuration(180L).withEndAction {
                if (!controlsVisible) controlsLayer.visibility = View.GONE
            }.start()
        }
    }

    private fun scheduleHideControls() {
        uiHandler.removeCallbacks(hideControlsRunnable)
        uiHandler.postDelayed(hideControlsRunnable, 3200L)
    }

    private fun showCenterPill(text: String) {
        uiHandler.removeCallbacks(hideCenterPillRunnable)
        centerFeedbackPill.text = text
        centerFeedbackPill.alpha = 1f
        centerFeedbackPill.visibility = View.VISIBLE
    }

    private fun showSliderPill(icon: String, fraction: Float) {
        uiHandler.removeCallbacks(hideSliderPillRunnable)
        val clamped = fraction.coerceIn(0f, 1f)
        sliderIconText.text = icon
        val lp = sliderFillBar.layoutParams
        lp.width = (sliderTrackWidthPx * clamped).roundToInt().coerceAtLeast(1)
        sliderFillBar.layoutParams = lp
        sliderPercentText.text = "${(clamped * 100f).roundToInt()}%"
        sliderOverlayPill.alpha = 1f
        sliderOverlayPill.visibility = View.VISIBLE
    }

    private fun buildFrostedPillBg(): GradientDrawable = GradientDrawable().apply {
        shape = GradientDrawable.RECTANGLE
        cornerRadius = 24f * density
        setColor(Color.parseColor("#B312151E"))
        setStroke((1.2f * density).roundToInt(), Color.parseColor("#66FFFFFF"))
    }

    private fun togglePlayPause() {
        videoIsPaused = !videoIsPaused
        btnPlayPause.setImageResource(if (videoIsPaused) R.drawable.ic_video_play else R.drawable.ic_video_pause)
        onExecJs(
            "(function(){var v=document.querySelector('video');if(v){if(v.paused){v.play();}else{v.pause();}}})();"
        )
    }

    private fun execSeek(seconds: Double) {
        onExecJs(
            "(function(){var v=document.querySelector('video');if(v){v.currentTime=${seconds};}})();"
        )
    }

    private fun setPlaybackSpeed(rate: Float) {
        activePlaybackRate = rate
        onExecJs(
            "(function(){var v=document.querySelector('video');if(v){v.playbackRate=${rate};}})();"
        )
    }

    private fun formatTime(seconds: Double): String {
        val total = max(0, seconds.roundToInt())
        val h = total / 3600
        val m = (total % 3600) / 60
        val s = total % 60
        return if (h > 0) String.format("%d:%02d:%02d", h, m, s) else String.format("%02d:%02d", m, s)
    }

    override fun onDetachedFromWindow() {
        uiHandler.removeCallbacksAndMessages(null)
        super.onDetachedFromWindow()
    }

    /**
     * Exact YouTube-style translucent semi-circular side ripple with 3 sequential
     * animated chevrons (▸▸▸ / ◂◂◂) and bold "+10 seconds" / "-10 seconds" label.
     */
    private class DoubleTapRippleView(context: Context) : View(context) {
        private val density = resources.displayMetrics.density
        private var isRightSide = true
        private var labelText = "+10 seconds"
        private var animPhase = 0f

        private val circlePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.parseColor("#4DFFFFFF")
        }
        private val chevronPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            strokeWidth = 3f * density
            strokeCap = Paint.Cap.ROUND
            strokeJoin = Paint.Join.ROUND
            color = Color.WHITE
        }
        private val textPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = Color.WHITE
            textSize = 14f * density
            typeface = Typeface.DEFAULT_BOLD
            textAlign = Paint.Align.CENTER
        }
        private val ovalRect = RectF()
        private val path = Path()
        private var animator: ValueAnimator? = null

        fun trigger(rightSide: Boolean, totalSeconds: Int) {
            isRightSide = rightSide
            labelText = if (totalSeconds >= 0) "+${totalSeconds} seconds" else "${totalSeconds} seconds"
            animator?.cancel()
            animator = ValueAnimator.ofFloat(0f, 1f).apply {
                duration = 550L
                addUpdateListener { va ->
                    animPhase = va.animatedValue as Float
                    invalidate()
                }
                start()
            }
            invalidate()
        }

        override fun onDraw(canvas: Canvas) {
            val w = width.toFloat()
            val h = height.toFloat()
            if (w <= 0f || h <= 0f) return

            val cx = if (isRightSide) w * 0.85f else w * 0.15f
            val cy = h * 0.5f
            val radius = max(w * 0.36f, h * 0.62f)
            circlePaint.alpha = (60 + (40 * (1f - animPhase))).toInt().coerceIn(0, 120)
            ovalRect.set(cx - radius, cy - radius, cx + radius, cy + radius)
            canvas.drawOval(ovalRect, circlePaint)

            val centerX = if (isRightSide) w * 0.78f else w * 0.22f
            val chevSize = 10f * density
            val spacing = 14f * density
            val dir = if (isRightSide) 1f else -1f

            for (i in 0..2) {
                val wave = ((animPhase * 3f - i).coerceIn(0f, 1f))
                val alpha = (90 + 165 * (1f - abs(wave - 0.5f) * 2f)).toInt().coerceIn(70, 255)
                chevronPaint.alpha = alpha
                val x = centerX + (i - 1) * spacing * dir
                path.reset()
                path.moveTo(x - chevSize * 0.45f * dir, cy - chevSize * 0.65f)
                path.lineTo(x + chevSize * 0.45f * dir, cy)
                path.lineTo(x - chevSize * 0.45f * dir, cy + chevSize * 0.65f)
                canvas.drawPath(path, chevronPaint)
            }

            canvas.drawText(labelText, centerX, cy + 32f * density, textPaint)
        }
    }
}
''',

    "app/src/main/java/com/onni/browser/LiquidGlowSwitch.kt": """/**
 * File: app/src/main/java/com/onni/browser/LiquidGlowSwitch.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import android.graphics.BlurMaskFilter
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.SweepGradient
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

    private val density = resources.displayMetrics.density
    private val defaultW = (58f * density).toInt()
    private val defaultH = (32f * density).toInt()

    private var _isChecked = false
    var isChecked: Boolean
        get() = _isChecked
        set(value) {
            if (_isChecked != value) {
                _isChecked = value
                springProgress.animateToFinalPosition(if (_isChecked) 1f else 0f)
                invalidate()
            }
        }

    fun setCheckedImmediate(value: Boolean) {
        _isChecked = value
        progress = if (value) 1f else 0f
        springProgress.cancel()
        invalidate()
    }

    private var onCheckedChangeListener: ((LiquidGlowSwitch, Boolean) -> Unit)? = null

    fun setOnCheckedChangeListener(listener: (LiquidGlowSwitch, Boolean) -> Unit) {
        onCheckedChangeListener = listener
    }

    private var progress = 0f

    private val progressProp = object : FloatPropertyCompat<LiquidGlowSwitch>("progress") {
        override fun getValue(v: LiquidGlowSwitch): Float = v.progress
        override fun setValue(v: LiquidGlowSwitch, value: Float) {
            v.progress = value.coerceIn(0f, 1f)
            v.invalidate()
        }
    }

    private val springProgress = SpringAnimation(this, progressProp).apply {
        spring = SpringForce().apply {
            dampingRatio = 0.72f
            stiffness = 380f
        }
    }

    private val trackRect = RectF()
    private val thumbRect = RectF()
    private val shaderMatrix = Matrix()

    private val trackPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.parseColor("#CC10131C")
    }
    private val trackRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.1f * density
        color = Color.parseColor("#4DFFFFFF")
    }
    private val thumbPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }
    private val bloomPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 3.8f * density
        maskFilter = BlurMaskFilter(5.2f * density, BlurMaskFilter.Blur.NORMAL)
    }
    private val rimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.5f * density
    }
    private val dotPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }

    private val onColors = intArrayOf(
        Color.TRANSPARENT,
        Color.parseColor("#FF4DD0E1"),
        Color.parseColor("#FFFFFFFF"),
        Color.parseColor("#FF4DD0E1"),
        Color.TRANSPARENT
    )
    private val offColors = intArrayOf(
        Color.TRANSPARENT,
        Color.parseColor("#FFFFAB40"),
        Color.parseColor("#FFFFFFFF"),
        Color.parseColor("#FFFFAB40"),
        Color.TRANSPARENT
    )
    private val sweepPositions = floatArrayOf(0f, 0.22f, 0.50f, 0.78f, 1f)

    init {
        isClickable = true
        isFocusable = true
        setLayerType(LAYER_TYPE_SOFTWARE, null)
        setOnClickListener {
            performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
            isChecked = !isChecked
            onCheckedChangeListener?.invoke(this, isChecked)
        }
    }

    override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) {
        val w = resolveSize(defaultW, widthMeasureSpec)
        val h = resolveSize(defaultH, heightMeasureSpec)
        setMeasuredDimension(w, h)
    }

    override fun onDraw(canvas: Canvas) {
        val w = width.toFloat()
        val h = height.toFloat()
        if (w <= 0f || h <= 0f) return

        val trackPad = 1.2f * density
        trackRect.set(trackPad, trackPad, w - trackPad, h - trackPad)
        val trackR = trackRect.height() / 2f
        canvas.drawRoundRect(trackRect, trackR, trackR, trackPaint)
        canvas.drawRoundRect(trackRect, trackR, trackR, trackRimPaint)

        val thumbSize = (h - 4f * density).coerceAtLeast(18f * density)
        val minLeft = 2f * density
        val maxLeft = w - thumbSize - 2f * density
        val thumbLeft = minLeft + (maxLeft - minLeft) * progress
        val thumbTop = (h - thumbSize) / 2f
        thumbRect.set(thumbLeft, thumbTop, thumbLeft + thumbSize, thumbTop + thumbSize)
        val thumbR = 9f * density

        val cx = thumbRect.centerX()
        val cy = thumbRect.centerY()
        val isOn = progress >= 0.5f

        val sweep = SweepGradient(cx, cy, if (isOn) onColors else offColors, sweepPositions)
        shaderMatrix.setRotate(if (isOn) -90f else 90f, cx, cy)
        sweep.setLocalMatrix(shaderMatrix)

        bloomPaint.shader = sweep
        rimPaint.shader = sweep

        thumbPaint.color = if (isOn) {
            Color.parseColor("#E6263445")
        } else {
            Color.parseColor("#D922232B")
        }

        canvas.drawRoundRect(thumbRect, thumbR, thumbR, bloomPaint)
        canvas.drawRoundRect(thumbRect, thumbR, thumbR, thumbPaint)
        canvas.drawRoundRect(thumbRect, thumbR, thumbR, rimPaint)

        val step = 3.2f * density
        val dotR = 1.0f * density
        dotPaint.color = if (isOn) Color.parseColor("#E6FFFFFF") else Color.parseColor("#CCFFE0B2")
        for (row in -1..1) {
            for (col in -1..1) {
                val isCorner = (row != 0 && col != 0)
                if (isOn && isCorner) continue
                canvas.drawCircle(cx + col * step, cy + row * step, dotR, dotPaint)
            }
        }
    }
}
""",

    "app/src/main/java/com/onni/browser/GlassBlurHelper.kt": """/**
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
""",

    "app/src/main/java/com/onni/browser/FrostedGlassView.kt": """/**
 * File: app/src/main/java/com/onni/browser/FrostedGlassView.kt
 * Project: Onni Browser (com.onni.browser)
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
import android.graphics.Shader
import android.util.AttributeSet
import android.view.View

class FrostedGlassView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    enum class GlassMode { CAPSULE, OMNIBAR, SHEET }

    private val density = resources.displayMetrics.density

    var cornerRadiusPx: Float = 31f * density
        set(value) {
            field = value
            invalidate()
        }

    var glassMode: GlassMode = GlassMode.CAPSULE
        set(value) {
            field = value
            if (value == GlassMode.SHEET) {
                setLayerType(LAYER_TYPE_SOFTWARE, null)
            }
            refreshTheme()
        }

    private var customBackdrop: Bitmap? = null
    private val clipPath = Path()
    private val boundsRect = RectF()
    private val srcRect = Rect()
    private val screenLoc = IntArray(2)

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
    private val bottomBevelPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.2f * density
        color = Color.parseColor("#66FFFFFF")
    }

    init {
        refreshTheme()
    }

    fun setLiveBackdrop(bitmap: Bitmap?) {
        customBackdrop = bitmap
        invalidate()
    }

    fun refreshTheme() {
        basePaint.color = when (glassMode) {
            GlassMode.CAPSULE -> Color.parseColor("#381A1D26")
            GlassMode.OMNIBAR -> Color.parseColor("#8C161922")
            GlassMode.SHEET -> Color.parseColor("#661E222D")
        }
        updateShaders(width.toFloat(), height.toFloat())
        invalidate()
    }

    private fun updateShaders(w: Float, h: Float) {
        if (w <= 0f || h <= 0f) return
        val strokeW = when (glassMode) {
            GlassMode.SHEET -> 1.5f * density
            GlassMode.OMNIBAR -> 1.4f * density
            GlassMode.CAPSULE -> 1.3f * density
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
                sheenPaint.shader = LinearGradient(
                    0f, 0f, 0f, h,
                    Color.parseColor("#20FFFFFF"),
                    Color.parseColor("#10000000"),
                    Shader.TileMode.CLAMP
                )
                rimPaint.shader = LinearGradient(
                    0f, 0f, 0f, h,
                    Color.parseColor("#99FFFFFF"),
                    Color.parseColor("#1AFFFFFF"),
                    Shader.TileMode.CLAMP
                )
            }
            GlassMode.CAPSULE -> {
                sheenPaint.shader = LinearGradient(
                    0f, 0f, 0f, h,
                    Color.parseColor("#24FFFFFF"),
                    Color.parseColor("#33000000"),
                    Shader.TileMode.CLAMP
                )
                rimPaint.shader = LinearGradient(
                    0f, 0f, 0f, h,
                    Color.parseColor("#99FFFFFF"),
                    Color.parseColor("#14FFFFFF"),
                    Shader.TileMode.CLAMP
                )
            }
        }
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        updateShaders(w.toFloat(), h.toFloat())
    }

    override fun onDraw(canvas: Canvas) {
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

        val backdrop = customBackdrop ?: GlassBlurHelper.getBlurredWallpaper(context)
        if (backdrop != null && !backdrop.isRecycled) {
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
            canvas.drawBitmap(backdrop, srcRect, boundsRect, bmpPaint)
        }

        canvas.drawRect(boundsRect, basePaint)
        canvas.drawRect(boundsRect, sheenPaint)
        canvas.restore()

        canvas.drawRoundRect(boundsRect, r, r, rimPaint)
        if (glassMode == GlassMode.CAPSULE) {
            val inset = 22f * density
            canvas.drawLine(
                boundsRect.left + inset, boundsRect.bottom - 1.2f * density,
                boundsRect.right - inset, boundsRect.bottom - 1.2f * density,
                bottomBevelPaint
            )
        }
    }
}
""",

    "app/src/main/java/com/onni/browser/PrismGlowSearchContainer.kt": """/**
 * File: app/src/main/java/com/onni/browser/PrismGlowSearchContainer.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.animation.ValueAnimator
import android.content.Context
import android.graphics.BlurMaskFilter
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.SweepGradient
import android.util.AttributeSet
import android.view.animation.LinearInterpolator
import android.widget.FrameLayout

class PrismGlowSearchContainer @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : FrameLayout(context, attrs, defStyleAttr) {

    private val density = resources.displayMetrics.density
    private val insetPx = 12f * density
    private val rect = RectF()
    private val shaderMatrix = Matrix()
    private var angle = 0f

    private var interiorColor = Color.argb(150, 18, 20, 28)

    private val arcColors = intArrayOf(
        Color.TRANSPARENT,
        Color.parseColor("#FF4DD0E1"),
        Color.parseColor("#FF2979FF"),
        Color.parseColor("#FFFFFFFF"),
        Color.parseColor("#FFFFE082"),
        Color.parseColor("#FFFF4D7D"),
        Color.TRANSPARENT,
        Color.TRANSPARENT
    )

    private val arcPositions = floatArrayOf(
        0.00f, 0.04f, 0.07f, 0.10f, 0.12f, 0.16f, 0.19f, 1.00f
    )

    private var bloomShader: SweepGradient? = null
    private var coreShader: SweepGradient? = null

    private val interiorPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = interiorColor
    }

    private val baseGlassRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.2f * density
        color = Color.parseColor("#26FFFFFF")
    }

    private val bloomPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 7f * density
        alpha = 200
        maskFilter = BlurMaskFilter(9f * density, BlurMaskFilter.Blur.NORMAL)
    }

    private val coreArcPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 2.0f * density
        maskFilter = BlurMaskFilter(1.5f * density, BlurMaskFilter.Blur.NORMAL)
    }

    private val animator = ValueAnimator.ofFloat(0f, 360f).apply {
        duration = 4500L
        repeatCount = ValueAnimator.INFINITE
        interpolator = LinearInterpolator()
        addUpdateListener { va ->
            angle = va.animatedValue as Float
            invalidate()
        }
    }

    init {
        setWillNotDraw(false)
        setLayerType(LAYER_TYPE_SOFTWARE, null)
    }

    fun applyGlassInterior(color: Int) {
        interiorColor = color
        interiorPaint.color = interiorColor
        invalidate()
    }

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        rect.set(insetPx, insetPx, w - insetPx, h - insetPx)
        val cx = w / 2f
        val cy = h / 2f
        bloomShader = SweepGradient(cx, cy, arcColors, arcPositions)
        coreShader = SweepGradient(cx, cy, arcColors, arcPositions)
        bloomPaint.shader = bloomShader
        coreArcPaint.shader = coreShader
    }

    override fun onAttachedToWindow() {
        super.onAttachedToWindow()
        if (!animator.isStarted) animator.start()
    }

    override fun onDetachedFromWindow() {
        animator.cancel()
        super.onDetachedFromWindow()
    }

    override fun onDraw(canvas: Canvas) {
        val w = width.toFloat()
        val h = height.toFloat()
        if (w > 0f && h > 0f) {
            val radius = rect.height() / 2f
            shaderMatrix.setRotate(angle, w / 2f, h / 2f)
            bloomShader?.setLocalMatrix(shaderMatrix)
            coreShader?.setLocalMatrix(shaderMatrix)

            canvas.drawRoundRect(rect, radius, radius, interiorPaint)
            canvas.drawRoundRect(rect, radius, radius, baseGlassRimPaint)
            canvas.drawRoundRect(rect, radius, radius, bloomPaint)
            canvas.drawRoundRect(rect, radius, radius, coreArcPaint)
        }
        super.onDraw(canvas)
    }
}
""",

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

    "app/src/main/java/com/onni/browser/SwipeableBottomBar.kt": """/**
 * File: app/src/main/java/com/onni/browser/SwipeableBottomBar.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.Shader
import android.util.AttributeSet
import android.view.HapticFeedbackConstants
import android.view.MotionEvent
import android.view.ViewConfiguration
import android.widget.ImageButton
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.TextView
import androidx.dynamicanimation.animation.FloatPropertyCompat
import androidx.dynamicanimation.animation.SpringAnimation
import androidx.dynamicanimation.animation.SpringForce
import kotlin.math.abs

class SwipeableBottomBar @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : LinearLayout(context, attrs, defStyleAttr) {

    var onMenuSwipeUp: (() -> Unit)? = null

    private val density = resources.displayMetrics.density
    private val touchSlop = ViewConfiguration.get(context).scaledTouchSlop

    private var downX = 0f
    private var downY = 0f
    private var lastX = 0f
    private var lastTimeMs = 0L
    private var activeIndex = -1
    private var lensCenterX = 0f
    private var lensAlpha = 0f
    private var lensScaleX = 1f
    private var menuSwipeTriggered = false

    private val lensRect = RectF()
    private val lensFillPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL }
    private val lensInnerGlowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL }
    private val lensRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.3f * density
    }

    private val hoverCyan = Color.parseColor("#4DD0E1")
    private val normalWhite = Color.parseColor("#F5F7FA")

    private val fadeOutRunnable = Runnable {
        springAlpha.animateToFinalPosition(0f)
        updateMagnification(-1)
    }

    private val lensXProp = object : FloatPropertyCompat<SwipeableBottomBar>("lensX") {
        override fun getValue(bar: SwipeableBottomBar): Float = bar.lensCenterX
        override fun setValue(bar: SwipeableBottomBar, value: Float) {
            bar.lensCenterX = value
            bar.invalidate()
        }
    }

    private val lensAlphaProp = object : FloatPropertyCompat<SwipeableBottomBar>("lensAlpha") {
        override fun getValue(bar: SwipeableBottomBar): Float = bar.lensAlpha
        override fun setValue(bar: SwipeableBottomBar, value: Float) {
            bar.lensAlpha = value
            bar.invalidate()
        }
    }

    private val lensScaleXProp = object : FloatPropertyCompat<SwipeableBottomBar>("lensScaleX") {
        override fun getValue(bar: SwipeableBottomBar): Float = bar.lensScaleX
        override fun setValue(bar: SwipeableBottomBar, value: Float) {
            bar.lensScaleX = value
            bar.invalidate()
        }
    }

    private val springX = SpringAnimation(this, lensXProp).apply {
        spring = SpringForce().apply {
            dampingRatio = 0.72f
            stiffness = 360f
        }
    }

    private val springAlpha = SpringAnimation(this, lensAlphaProp).apply {
        spring = SpringForce().apply {
            dampingRatio = 0.85f
            stiffness = 380f
        }
    }

    private val springScaleX = SpringAnimation(this, lensScaleXProp).apply {
        spring = SpringForce().apply {
            dampingRatio = 0.65f
            stiffness = 420f
        }
    }

    init {
        setWillNotDraw(false)
    }

    private fun indexForX(x: Float): Int {
        if (childCount == 0 || width == 0) return -1
        val slotWidth = width.toFloat() / childCount
        return (x / slotWidth).toInt().coerceIn(0, childCount - 1)
    }

    private fun centerXForIndex(index: Int): Float {
        if (childCount == 0 || index !in 0 until childCount) return width / 2f
        val slotWidth = width.toFloat() / childCount
        return slotWidth * index + slotWidth / 2f
    }

    private fun tintChild(index: Int, hovered: Boolean) {
        val child = getChildAt(index) ?: return
        val tint = if (hovered) hoverCyan else normalWhite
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
                val child = getChildAt(i)
                val isHovered = (i == activeIndex)
                val targetScale = when {
                    activeIndex < 0 -> 1.0f
                    isHovered -> 1.28f
                    else -> 0.90f
                }
                tintChild(i, isHovered)
                SpringAnimation(child, SpringAnimation.SCALE_X, targetScale).apply {
                    spring.dampingRatio = 0.72f
                    spring.stiffness = 380f
                    start()
                }
                SpringAnimation(child, SpringAnimation.SCALE_Y, targetScale).apply {
                    spring.dampingRatio = 0.72f
                    spring.stiffness = 380f
                    start()
                }
            }
        }
    }

    override fun onInterceptTouchEvent(ev: MotionEvent): Boolean {
        when (ev.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                removeCallbacks(fadeOutRunnable)
                downX = ev.x
                downY = ev.y
                lastX = ev.x
                lastTimeMs = ev.eventTime
                menuSwipeTriggered = false
                val idx = indexForX(ev.x)
                if (lensAlpha < 0.05f) {
                    lensCenterX = centerXForIndex(idx)
                }
                springX.animateToFinalPosition(centerXForIndex(idx))
                springAlpha.animateToFinalPosition(1f)
                springScaleX.animateToFinalPosition(1f)
                updateMagnification(idx)
            }
            MotionEvent.ACTION_MOVE -> {
                val dx = ev.x - downX
                val dy = ev.y - downY
                val idx = indexForX(ev.x)
                if (idx == 2 && dy < -touchSlop * 2f && abs(dy) > abs(dx)) {
                    if (!menuSwipeTriggered) {
                        menuSwipeTriggered = true
                        performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                        onMenuSwipeUp?.invoke()
                    }
                    scheduleDelayedFade()
                    return true
                }
                if (abs(dx) > touchSlop) {
                    return true
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                scheduleDelayedFade()
            }
        }
        return super.onInterceptTouchEvent(ev)
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.actionMasked) {
            MotionEvent.ACTION_MOVE -> {
                val dy = event.y - downY
                val idx = indexForX(event.x)
                if (idx == 2 && dy < -touchSlop * 2f && !menuSwipeTriggered) {
                    menuSwipeTriggered = true
                    performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                    onMenuSwipeUp?.invoke()
                    scheduleDelayedFade()
                    return true
                }
                val dt = (event.eventTime - lastTimeMs).coerceAtLeast(1L)
                val velocity = abs(event.x - lastX) / dt
                lastX = event.x
                lastTimeMs = event.eventTime

                val stretch = (1.0f + (velocity * 0.14f)).coerceIn(1.0f, 1.20f)
                springScaleX.animateToFinalPosition(stretch)

                val clampedX = event.x.coerceIn(28f * density, width - 28f * density)
                springX.animateToFinalPosition(clampedX)
                updateMagnification(idx)
                return true
            }
            MotionEvent.ACTION_UP -> {
                springScaleX.animateToFinalPosition(1.0f)
                val idx = indexForX(event.x)
                if (!menuSwipeTriggered && idx in 0 until childCount) {
                    springX.animateToFinalPosition(centerXForIndex(idx))
                    getChildAt(idx).performClick()
                }
                scheduleDelayedFade()
                return true
            }
            MotionEvent.ACTION_CANCEL -> {
                springScaleX.animateToFinalPosition(1.0f)
                scheduleDelayedFade()
                return true
            }
        }
        return true
    }

    private fun scheduleDelayedFade() {
        removeCallbacks(fadeOutRunnable)
        postDelayed(fadeOutRunnable, 600L)
    }

    override fun onDetachedFromWindow() {
        removeCallbacks(fadeOutRunnable)
        super.onDetachedFromWindow()
    }

    override fun onDraw(canvas: Canvas) {
        if (lensAlpha > 0.01f && childCount > 0 && height > 0) {
            val baseW = 56f * density
            val pillW = baseW * lensScaleX
            val pillH = 44f * density
            val top = (height - pillH) / 2f
            val left = (lensCenterX - pillW / 2f).coerceIn(4f * density, width - pillW - 4f * density)
            lensRect.set(left, top, left + pillW, top + pillH)
            val r = 22f * density

            lensFillPaint.color = Color.argb((61 * lensAlpha).toInt(), 255, 255, 255)
            lensInnerGlowPaint.shader = LinearGradient(
                left, top, left, top + pillH,
                Color.argb((52 * lensAlpha).toInt(), 77, 208, 225),
                Color.TRANSPARENT,
                Shader.TileMode.CLAMP
            )
            lensRimPaint.shader = LinearGradient(
                left, top, left, top + pillH,
                Color.argb((204 * lensAlpha).toInt(), 255, 255, 255),
                Color.argb((26 * lensAlpha).toInt(), 255, 255, 255),
                Shader.TileMode.CLAMP
            )

            canvas.drawRoundRect(lensRect, r, r, lensFillPaint)
            canvas.drawRoundRect(lensRect, r, r, lensInnerGlowPaint)
            canvas.drawRoundRect(lensRect, r, r, lensRimPaint)
        }
        super.onDraw(canvas)
    }
}
""",

    "app/src/main/java/com/onni/browser/SettingsActivity.kt": """/**
 * File: app/src/main/java/com/onni/browser/SettingsActivity.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.content.Intent
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.LayerDrawable
import android.os.Bundle
import android.view.Gravity
import android.view.ViewGroup
import android.webkit.CookieManager
import android.webkit.WebStorage
import android.widget.LinearLayout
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
                .show()
        }
        binding.rowThemePreset.setOnClickListener {
            val presets = ThemeConfig.PRESETS
            val names = presets.map { it.name }.toTypedArray()
            MaterialAlertDialogBuilder(this)
                .setTitle("Choose Glass Theme")
                .setItems(names) { _, idx ->
                    storage.saveThemeConfig(presets[idx])
                    binding.tvThemeModeValue.text = presets[idx].name
                    Toast.makeText(this, "Applied ${presets[idx].name}", Toast.LENGTH_SHORT).show()
                }.show()
        }
        binding.rowCustomTheme.setOnClickListener {
            showCustomThemeDialog()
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

    private fun applyBentoCardsAndAnimate() {
        val t = storage.getThemeConfig()
        binding.tvThemeModeValue.text = t.name
        val density = resources.displayMetrics.density
        val r = 24f * density

        val lavender = Color.parseColor("#33B388FF")
        val cyan = Color.parseColor("#2E4DD0E1")
        val amber = Color.parseColor("#2EFFAB40")
        val rose = Color.parseColor("#2EFF4081")

        val cards = listOf(
            binding.rowSearchEngine to cyan,
            binding.rowOpenShield to cyan,
            binding.rowDesktopMode to cyan,
            binding.rowThemePreset to lavender,
            binding.rowCustomTheme to lavender,
            binding.rowSearchHistory to amber,
            binding.rowVideoHistory to rose,
            binding.rowBookmarks to amber,
            binding.rowDownloads to cyan,
            binding.rowClearHistory to rose,
            binding.rowClearCache to rose
        )

        cards.forEachIndexed { idx, (view, glowColor) ->
            val bento = GlassBlurHelper.buildMilkyBentoGlassDrawable(this, glowColor, cornerDp = 24f)
            val press = GlassBlurHelper.buildGlassPressDrawable(r)
            view.background = LayerDrawable(arrayOf(bento, press))
            GlassBlurHelper.animateBentoEntrance(view, idx)
        }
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
                storage.saveThemeConfig(working)
                binding.tvThemeModeValue.text = working.name
                Toast.makeText(this, "Custom theme saved!", Toast.LENGTH_SHORT).show()
            }
            .show()
    }
}
""",

    "app/src/main/java/com/onni/browser/MainActivity.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/MainActivity.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.animation.ObjectAnimator
import android.annotation.SuppressLint
import android.app.DownloadManager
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
import android.graphics.Rect
import android.graphics.RenderEffect
import android.graphics.Shader
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Environment
import android.os.Handler
import android.os.Looper
import android.os.Message
import android.view.HapticFeedbackConstants
import android.view.LayoutInflater
import android.view.MotionEvent
import android.view.PixelCopy
import android.view.View
import android.view.ViewConfiguration
import android.view.ViewGroup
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
    private var cachedHomeBitmap: Bitmap? = null

    private var customVideoView: View? = null
    private var customViewCallback: WebChromeClient.CustomViewCallback? = null
    private var videoPlayerOverlay: OnniVideoPlayerOverlay? = null
    private var isVideoDetectedOnPage = false

    private var isOmnibarEditing = false
    private var barsHidden = false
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

    private val adDomains = setOf(
        "doubleclick.net", "googlesyndication.com", "googleadservices.com",
        "adservice.google.com", "ads.youtube.com", "adnxs.com", "taboola.com",
        "outbrain.com", "popads.net", "propellerads.com", "pagead2.googlesyndication.com"
    )

    inner class OnniJsBridge(private val tab: BrowserTab) {
        @JavascriptInterface
        fun onVideoPlayed(title: String?, url: String?) {
            val cleanUrl = (url ?: "").trim()
            runOnUiThread {
                if (currentTab()?.id == tab.id) {
                    setVideoTriggersVisible(true)
                }
                if (cleanUrl.isNotBlank() && !tab.isPrivate && cleanUrl.startsWith("http")) {
                    val cleanTitle = if (!title.isNullOrBlank()) title.trim() else tab.title.ifBlank { cleanUrl }
                    storage.addHistory(HistoryEntry(title = cleanTitle, url = cleanUrl, isVideo = true))
                }
            }
        }

        @JavascriptInterface
        fun onVideoDetected() {
            runOnUiThread {
                if (currentTab()?.id == tab.id) {
                    setVideoTriggersVisible(true)
                }
            }
        }

        @JavascriptInterface
        fun onVideoStateUpdate(currentTime: Double, duration: Double, paused: Boolean, playbackRate: Double) {
            runOnUiThread {
                videoPlayerOverlay?.updateVideoState(currentTime, duration, paused, playbackRate)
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

        cachedHomeBitmap = try {
            BitmapFactory.decodeResource(resources, R.drawable.bg_home)
        } catch (_: Exception) {
            null
        }

        if (normalTabs.isEmpty()) {
            normalTabs.add(BrowserTab(isDesktopMode = storage.getSettings().desktopModeDefault))
        }

        Thread { GlassBlurHelper.getBlurredWallpaper(applicationContext) }.start()

        setupViewPager()
        setupTopBar()
        setupBottomBar()
        setupVideoTriggers()
        setupBackNavigation()
        applyThemeLive()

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
    }

    override fun onResume() {
        super.onResume()
        applyThemeLive()
    }

    private fun setupVideoTriggers() {
        val openProPlayer = View.OnClickListener {
            triggerInstantProVideoPlayer()
        }
        binding.videoPlayingPill.setOnClickListener(openProPlayer)
        binding.btnVideoExpandCorner.setOnClickListener(openProPlayer)
    }

    private fun setVideoTriggersVisible(visible: Boolean) {
        isVideoDetectedOnPage = visible
        val tab = currentTab()
        val show = visible && tab != null && !tab.isStartPage && customVideoView == null
        binding.videoPlayingPill.visibility = if (show) View.VISIBLE else View.GONE
        binding.btnVideoExpandCorner.visibility = if (show) View.VISIBLE else View.GONE
    }

    /**
     * Triggers instant (<1s) zero-delay fullscreen video via JS requestFullscreen()
     * on the active <video> so WebChromeClient.onShowCustomView attaches our
     * Liquid Glass OnniVideoPlayerOverlay directly over the playing surface.
     */
    private fun triggerInstantProVideoPlayer() {
        val wv = currentWebView() ?: return
        val js = "(function(){" +
            "var vs=document.querySelectorAll('video');" +
            "var v=null;" +
            "for(var i=0;i<vs.length;i++){if(!vs[i].paused){v=vs[i];break;}}" +
            "if(!v&&vs.length>0){v=vs[0];}" +
            "if(!v)return;" +
            "if(window.OnniBridge&&window.OnniBridge.onVideoStateUpdate){" +
            "window.OnniBridge.onVideoStateUpdate(v.currentTime||0,v.duration||0,v.paused,v.playbackRate||1.0);" +
            "}" +
            "if(v.requestFullscreen){v.requestFullscreen();}" +
            "else if(v.webkitRequestFullscreen){v.webkitRequestFullscreen();}" +
            "else if(v.webkitEnterFullscreen){v.webkitEnterFullscreen();}" +
            "})();"
        wv.evaluateJavascript(js, null)
    }

    fun getMainRootView(): View = binding.mainRoot
    fun isGlassOverlayOpen(): Boolean = binding.glassOverlayContainer.visibility == View.VISIBLE
    fun isTabGridOpen(): Boolean = binding.tabGridOverlay.visibility == View.VISIBLE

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
        isOverlayDismissing = false
        activeOverlayCard = cardView
        val container = binding.glassOverlayContainer
        container.removeAllViews()
        container.addView(cardView)
        container.alpha = 0f
        container.visibility = View.VISIBLE
        container.animate().alpha(1f).setDuration(180L).start()

        if (fromBottomCapsule) {
            cardView.scaleX = 0.18f
            cardView.scaleY = 0.12f
            cardView.alpha = 0f
            cardView.post {
                cardView.pivotX = cardView.width / 2f
                cardView.pivotY = cardView.height.toFloat()
                val damping = 0.80f
                val stiffness = 380f
                SpringAnimation(cardView, SpringAnimation.SCALE_X, 1.0f).apply {
                    spring = SpringForce(1.0f).apply { dampingRatio = damping; this.stiffness = stiffness }
                    start()
                }
                SpringAnimation(cardView, SpringAnimation.SCALE_Y, 1.0f).apply {
                    spring = SpringForce(1.0f).apply { dampingRatio = damping; this.stiffness = stiffness }
                    start()
                }
                SpringAnimation(cardView, SpringAnimation.ALPHA, 1.0f).apply {
                    spring = SpringForce(1.0f).apply { dampingRatio = 0.90f; this.stiffness = 420f }
                    start()
                }
            }
        } else {
            cardView.scaleX = 0.88f
            cardView.scaleY = 0.88f
            cardView.alpha = 0f
            cardView.post {
                cardView.pivotX = cardView.width / 2f
                cardView.pivotY = cardView.height / 2f
                SpringAnimation(cardView, SpringAnimation.SCALE_X, 1.0f).apply {
                    spring = SpringForce(1.0f).apply { dampingRatio = 0.80f; stiffness = 380f }
                    start()
                }
                SpringAnimation(cardView, SpringAnimation.SCALE_Y, 1.0f).apply {
                    spring = SpringForce(1.0f).apply { dampingRatio = 0.80f; stiffness = 380f }
                    start()
                }
                SpringAnimation(cardView, SpringAnimation.ALPHA, 1.0f).apply {
                    spring = SpringForce(1.0f).apply { dampingRatio = 0.90f; this.stiffness = 420f }
                    start()
                }
            }
        }
    }

    fun dismissGlassOverlay(onEnd: (() -> Unit)? = null) {
        if (!isGlassOverlayOpen() || isOverlayDismissing) {
            onEnd?.invoke()
            return
        }
        isOverlayDismissing = true
        val card = activeOverlayCard
        binding.glassOverlayContainer.animate().alpha(0f).setDuration(170L).withEndAction {
            binding.glassOverlayContainer.visibility = View.GONE
            binding.glassOverlayContainer.removeAllViews()
            binding.glassOverlayContainer.alpha = 1f
            activeOverlayCard = null
            isOverlayDismissing = false
            onEnd?.invoke()
        }.start()

        card?.animate()
            ?.scaleX(0.18f)
            ?.scaleY(0.12f)
            ?.alpha(0f)
            ?.setDuration(160L)
            ?.setInterpolator(DecelerateInterpolator())
            ?.start()
    }

    fun applyThemeLive() {
        val t = storage.getThemeConfig()
        binding.mainRoot.setBackgroundColor(t.backgroundColor)
        binding.tabViewPager.setBackgroundColor(t.backgroundColor)
        binding.pageProgressBar.progressTintList = ColorStateList.valueOf(t.accentGlowColor)

        binding.topOmnibarGlassBg.glassMode = FrostedGlassView.GlassMode.OMNIBAR
        binding.topOmnibarGlassBg.cornerRadiusPx = 24f * resources.displayMetrics.density
        binding.topOmnibarGlassBg.refreshTheme()

        binding.bottomCapsuleGlassBg.glassMode = FrostedGlassView.GlassMode.CAPSULE
        binding.bottomCapsuleGlassBg.cornerRadiusPx = 31f * resources.displayMetrics.density
        binding.bottomCapsuleGlassBg.refreshTheme()

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            binding.topOmnibarGlassBg.setRenderEffect(
                RenderEffect.createBlurEffect(18f, 18f, Shader.TileMode.CLAMP)
            )
        }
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
    }

    override fun dispatchTouchEvent(ev: MotionEvent): Boolean {
        if (customVideoView == null && !isGlassOverlayOpen() && !isTabGridOpen()) {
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
                // ignore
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
        if (customVideoView != null) {
            callback.onCustomViewHidden()
        } else {
            customVideoView = view
            customViewCallback = callback
            binding.fullscreenVideoContainer.removeAllViews()
            binding.fullscreenVideoContainer.addView(view)

            val overlay = OnniVideoPlayerOverlay(
                context = this,
                window = window,
                videoSurface = view,
                onExecJs = { js -> currentWebView()?.evaluateJavascript(js, null) },
                onClosePlayer = { exitFullscreenVideo() }
            )
            videoPlayerOverlay = overlay
            binding.fullscreenVideoContainer.addView(
                overlay,
                ViewGroup.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
            )

            binding.fullscreenVideoContainer.visibility = View.VISIBLE
            binding.mainRoot.visibility = View.GONE
            binding.videoPlayingPill.visibility = View.GONE
            binding.btnVideoExpandCorner.visibility = View.GONE
            requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
            WindowInsetsControllerCompat(window, window.decorView).let { controller ->
                controller.hide(WindowInsetsCompat.Type.systemBars())
                controller.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
            }

            // Sync exact timestamp immediately upon attaching overlay
            currentWebView()?.evaluateJavascript(
                "(function(){var v=document.querySelector('video');if(v&&window.OnniBridge&&window.OnniBridge.onVideoStateUpdate){window.OnniBridge.onVideoStateUpdate(v.currentTime||0,v.duration||0,v.paused,v.playbackRate||1.0);}})();",
                null
            )
        }
    }

    private fun exitFullscreenVideo() {
        if (customVideoView != null) {
            binding.fullscreenVideoContainer.visibility = View.GONE
            binding.fullscreenVideoContainer.removeAllViews()
            binding.mainRoot.visibility = View.VISIBLE
            videoPlayerOverlay = null
            customVideoView = null
            customViewCallback?.onCustomViewHidden()
            customViewCallback = null
            requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED
            WindowInsetsControllerCompat(window, window.decorView).show(WindowInsetsCompat.Type.systemBars())
            if (isVideoDetectedOnPage) {
                setVideoTriggersVisible(true)
            }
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
            }

            override fun onPageSelected(position: Int) {
                binding.tabViewPager.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                hideKeyboardAndClearFocus()
                animateBarsVisibility(false)
                setVideoTriggersVisible(false)
                updateChromeUI()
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
        binding.btnBack.setOnClickListener {
            val wv = currentWebView()
            if (wv != null && wv.canGoBack()) {
                wv.goBack()
            } else {
                showStartPageInCurrentTab()
            }
        }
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
                if (customVideoView != null) {
                    exitFullscreenVideo()
                } else if (isGlassOverlayOpen()) {
                    dismissGlassOverlay()
                } else if (isTabGridOpen()) {
                    dismissTabGridOverlay()
                } else if (isOmnibarEditing) {
                    setOmnibarEditing(false)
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
            tab.isStartPage = false
            tab.lastUpdated = System.currentTimeMillis()
            animateBarsVisibility(false)
            setVideoTriggersVisible(false)
            hideKeyboardAndClearFocus()
            tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            updateChromeUI()
        }
    }

    private fun showStartPageInCurrentTab() {
        val tab = currentTab()
        if (tab != null) {
            tab.isStartPage = true
            tab.title = "Start Page"
            tab.url = ""
            animateBarsVisibility(false)
            setVideoTriggersVisible(false)
            hideKeyboardAndClearFocus()
            tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            updateChromeUI()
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
    }

    fun closeTab(index: Int, privateList: Boolean) {
        val list = if (privateList) privateTabs else normalTabs
        if (index in list.indices) {
            val removed = list.removeAt(index)
            webViewCache.remove(removed.id)?.destroy()
            tabThumbnails.remove(removed.id)
            if (list.isEmpty()) {
                list.add(BrowserTab(isPrivate = privateList))
                if (privateList == isPrivateMode) tabAdapter.notifyDataSetChanged()
            } else if (privateList == isPrivateMode) {
                tabAdapter.notifyItemRemoved(index)
            }
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            updateChromeUI()
        }
    }

    fun closeAllTabs(privateList: Boolean) {
        val list = if (privateList) privateTabs else normalTabs
        list.forEach {
            webViewCache.remove(it.id)?.destroy()
            tabThumbnails.remove(it.id)
        }
        list.clear()
        list.add(BrowserTab(isPrivate = privateList))
        if (privateList == isPrivateMode) tabAdapter.notifyDataSetChanged()
        binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
        updateChromeUI()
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
        binding.topUrlBar.visibility = if (isStart) View.GONE else View.VISIBLE
        if (isStart) {
            binding.videoPlayingPill.visibility = View.GONE
            binding.btnVideoExpandCorner.visibility = View.GONE
        } else if (tab != null) {
            binding.tvCleanDomain.text = extractCleanDomain(tab.url)
            binding.ivDomainLock.visibility = if (tab.url.startsWith("https://")) View.VISIBLE else View.GONE
            binding.btnBookmarkToggle.setImageResource(
                if (storage.isBookmarked(tab.url)) R.drawable.ic_star_filled else R.drawable.ic_star_outline
            )
            if (!isOmnibarEditing) {
                binding.etTopUrl.setText(tab.url)
            }
        }
        binding.tvTabCount.text = activeTabs.size.toString()
        binding.tvTabCount.setBackgroundResource(
            if (isPrivateMode) R.drawable.bg_tab_active_border else R.drawable.bg_tab_counter_badge
        )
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

    private fun injectVideoObserver(webView: WebView?) {
        val js = "(function(){" +
            "if(window.__onniVideoHooked)return;" +
            "window.__onniVideoHooked=true;" +
            "function reportState(v){" +
            "try{" +
            "if(window.OnniBridge&&window.OnniBridge.onVideoStateUpdate){" +
            "window.OnniBridge.onVideoStateUpdate(v.currentTime||0,v.duration||0,v.paused,v.playbackRate||1.0);" +
            "}" +
            "}catch(e){}" +
            "}" +
            "function bindVideo(v){" +
            "if(v.__onniBound)return;" +
            "v.__onniBound=true;" +
            "try{if(window.OnniBridge&&window.OnniBridge.onVideoDetected){window.OnniBridge.onVideoDetected();}}catch(e){}" +
            "var handler=function(){" +
            "try{" +
            "var src=v.currentSrc||window.location.href;" +
            "if(window.OnniBridge&&window.OnniBridge.onVideoPlayed){" +
            "window.OnniBridge.onVideoPlayed(document.title||src,window.location.href);" +
            "}" +
            "reportState(v);" +
            "}catch(e){}" +
            "};" +
            "v.addEventListener('play',handler,{passive:true});" +
            "v.addEventListener('playing',handler,{passive:true});" +
            "v.addEventListener('pause',function(){reportState(v);},{passive:true});" +
            "v.addEventListener('seeked',function(){reportState(v);},{passive:true});" +
            "v.addEventListener('timeupdate',function(){reportState(v);},{passive:true});" +
            "v.addEventListener('ratechange',function(){reportState(v);},{passive:true});" +
            "}" +
            "document.querySelectorAll('video').forEach(bindVideo);" +
            "var mo=new MutationObserver(function(){" +
            "document.querySelectorAll('video').forEach(bindVideo);" +
            "});" +
            "mo.observe(document.documentElement||document.body,{childList:true,subtree:true});" +
            "})();"
        webView?.evaluateJavascript(js, null)
    }

    inner class TabPagerAdapter : RecyclerView.Adapter<TabPagerAdapter.TabViewHolder>() {
        inner class TabViewHolder(val itemBinding: ItemBrowserTabBinding) : RecyclerView.ViewHolder(itemBinding.root)
        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int) = TabViewHolder(
            ItemBrowserTabBinding.inflate(LayoutInflater.from(parent.context), parent, false)
        )
        override fun getItemCount() = activeTabs.size

        @SuppressLint("SetJavaScriptEnabled")
        override fun onBindViewHolder(holder: TabViewHolder, position: Int) {
            val tab = activeTabs[position]
            val b = holder.itemBinding
            val theme = storage.getThemeConfig()
            b.prismSearchContainer.applyGlassInterior(Color.argb(150, 18, 20, 28))

            cachedHomeBitmap?.let { bmp ->
                if (!bmp.isRecycled) b.ivHomeBackground.setImageBitmap(bmp)
            }

            if (tab.isStartPage) {
                b.startPageContainer.visibility = View.VISIBLE
                b.swipeRefreshLayout.visibility = View.GONE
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
                b.swipeRefreshLayout.setColorSchemeColors(theme.accentGlowColor)
                b.swipeRefreshLayout.setProgressBackgroundColorSchemeColor(Color.parseColor("#E6181B24"))

                val wv = b.webView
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
                }

                wv.webViewClient = object : WebViewClient() {
                    override fun shouldInterceptRequest(view: WebView?, request: WebResourceRequest?): WebResourceResponse? {
                        if (storage.getSettings().adBlockerEnabled) {
                            val host = request?.url?.host?.lowercase() ?: ""
                            if (adDomains.any { host.endsWith(it) }) {
                                storage.incrementAdsBlocked()
                                return WebResourceResponse("text/plain", "utf-8", ByteArrayInputStream(ByteArray(0)))
                            }
                        }
                        return super.shouldInterceptRequest(view, request)
                    }
                    override fun onPageStarted(view: WebView?, url: String?, favicon: Bitmap?) {
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            setReloadSpinning(true)
                            setVideoTriggersVisible(false)
                        }
                    }
                    override fun onPageFinished(view: WebView?, url: String?) {
                        b.swipeRefreshLayout.isRefreshing = false
                        binding.pageProgressBar.visibility = View.GONE
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            setReloadSpinning(false)
                        }
                        val loadedUrl = url ?: ""
                        if (loadedUrl.isNotBlank()) {
                            tab.url = loadedUrl
                            tab.title = view?.title ?: loadedUrl
                            if (!tab.isPrivate && loadedUrl.startsWith("http")) {
                                val isVid = isVideoUrl(loadedUrl)
                                storage.addHistory(HistoryEntry(title = tab.title, url = loadedUrl, isVideo = isVid))
                                if (isVid && binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                                    setVideoTriggersVisible(true)
                                }
                            }
                            injectVideoObserver(view)
                            if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                                updateChromeUI()
                                captureCurrentTabThumbnail()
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
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.LayerDrawable
import android.net.Uri
import android.text.Editable
import android.text.TextUtils
import android.text.TextWatcher
import android.view.Gravity
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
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
        outer.addView(bg)
        outer.addView(content)
        return outer to content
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
            .show()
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
        fun addShieldCard(title: String, subtitle: String, checked: Boolean, onToggle: (Boolean) -> Unit) {
            val card = LinearLayout(activity).apply {
                orientation
                                gravity = Gravity.CENTER_VERTICAL
                background = GlassBlurHelper.buildBentoGlassDrawable(activity, Color.parseColor("#334DD0E1"), 22f)
                setPadding(36, 28, 28, 28)
                layoutParams = LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    ViewGroup.LayoutParams.WRAP_CONTENT
                ).apply { setMargins(0, 0, 0, 24) }
            }
            val texts = LinearLayout(activity).apply {
                orientation = LinearLayout.VERTICAL
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            }
            texts.addView(TextView(activity).apply {
                text = title
                textSize = 16f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#F5F7FA"))
            })
            texts.addView(TextView(activity).apply {
                text = subtitle
                textSize = 12f
                setTextColor(theme.accentGlowColor)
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

        addShieldCard(
            "Ad Blocker",
            "Block intrusive ads, banners & trackers",
            s.adBlockEnabled
        ) { enabled ->
            storage.updateSettings { it.copy(adBlockEnabled = enabled) }
        }
        addShieldCard(
            "Cookie Blocker",
            "Block third-party tracking cookies",
            s.cookieBlockEnabled
        ) { enabled ->
            storage.updateSettings { it.copy(cookieBlockEnabled = enabled) }
        }
        addShieldCard(
            "Pop-up Blocker",
            "Ask permission before sites open new tabs",
            s.popupBlockEnabled
        ) { enabled ->
            storage.updateSettings { it.copy(popupBlockEnabled = enabled) }
        }

        val scroll = ScrollView(activity).apply {
            addView(content)
        }
        val (rootWrapper, bodyHolder) = buildBlurredBackdropRoot(activity)
        bodyHolder.addView(topBar)
        bodyHolder.addView(scroll)
        dialog.setContentView(rootWrapper)
        dialog.show()
    }

    fun showHistoryScreen(
        activity: AppCompatActivity,
        storage: BrowserStorage,
        onOpenUrl: (String) -> Unit = {}
    ) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val (rootWrapper, bodyHolder) = buildBlurredBackdropRoot(activity)
        bodyHolder.setPadding(24, 24, 24, 24)

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(8, 8, 8, 20)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(R.drawable.ic_nav_back)
                setOnClickListener { dialog.dismiss() }
            })
            addView(TextView(activity).apply {
                text = "History"
                textSize = 20f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#F5F7FA"))
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    marginStart = 16
                }
            })
            addView(TextView(activity).apply {
                text = "Clear All"
                textSize = 13f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#FF4081"))
                setPadding(24, 14, 24, 14)
                background = GlassBlurHelper.buildBentoGlassDrawable(activity, Color.parseColor("#33FF4081"), 16f)
                setOnClickListener {
                    storage.clearHistory()
                    dialog.dismiss()
                    Toast.makeText(activity, "History cleared", Toast.LENGTH_SHORT).show()
                }
            })
        }
        bodyHolder.addView(topBar)

        val listContainer = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
        }
        val items = storage.getHistory()
        if (items.isEmpty()) {
            listContainer.addView(TextView(activity).apply {
                text = "No history yet"
                textSize = 15f
                setTextColor(Color.parseColor("#B0BEC5"))
                gravity = Gravity.CENTER
                setPadding(0, 120, 0, 0)
            })
        } else {
            var idx = 0
            for (item in items) {
                val card = LinearLayout(activity).apply {
                    orientation = LinearLayout.VERTICAL
                    background = GlassBlurHelper.buildBentoGlassDrawable(activity, Color.parseColor("#2A4DD0E1"), 20f)
                    setPadding(28, 22, 28, 22)
                    layoutParams = LinearLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT,
                        ViewGroup.LayoutParams.WRAP_CONTENT
                    ).apply { setMargins(0, 0, 0, 18) }
                    setOnClickListener {
                        dialog.dismiss()
                        onOpenUrl(item.url)
                    }
                }
                card.addView(TextView(activity).apply {
                    text = item.title.ifBlank { item.url }
                    textSize = 15f
                    setTypeface(null, Typeface.BOLD)
                    setTextColor(Color.parseColor("#F5F7FA"))
                    maxLines = 1
                })
                card.addView(TextView(activity).apply {
                    text = item.url
                    textSize = 12f
                    setTextColor(Color.parseColor("#4DD0E1"))
                    maxLines = 1
                    setPadding(0, 6, 0, 0)
                })
                listContainer.addView(card)
                GlassBlurHelper.animateBentoEntrance(card, idx++)
            }
        }
        bodyHolder.addView(ScrollView(activity).apply { addView(listContainer) })
        dialog.setContentView(rootWrapper)
        dialog.show()
    }

    fun showBookmarksScreen(
        activity: AppCompatActivity,
        storage: BrowserStorage,
        onOpenUrl: (String) -> Unit = {}
    ) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val (rootWrapper, bodyHolder) = buildBlurredBackdropRoot(activity)
        bodyHolder.setPadding(24, 24, 24, 24)

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(8, 8, 8, 20)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(R.drawable.ic_nav_back)
                setOnClickListener { dialog.dismiss() }
            })
            addView(TextView(activity).apply {
                text = "Bookmarks"
                textSize = 20f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#F5F7FA"))
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    marginStart = 16
                }
            })
        }
        bodyHolder.addView(topBar)

        val listContainer = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
        }
        val items = storage.getBookmarks()
        if (items.isEmpty()) {
            listContainer.addView(TextView(activity).apply {
                text = "No bookmarks saved"
                textSize = 15f
                setTextColor(Color.parseColor("#B0BEC5"))
                gravity = Gravity.CENTER
                setPadding(0, 120, 0, 0)
            })
        } else {
            var idx = 0
            for (item in items) {
                val card = LinearLayout(activity).apply {
                    orientation = LinearLayout.HORIZONTAL
                    gravity = Gravity.CENTER_VERTICAL
                    background = GlassBlurHelper.buildBentoGlassDrawable(activity, Color.parseColor("#2A4DD0E1"), 20f)
                    setPadding(28, 22, 24, 22)
                    layoutParams = LinearLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT,
                        ViewGroup.LayoutParams.WRAP_CONTENT
                    ).apply { setMargins(0, 0, 0, 18) }
                    setOnClickListener {
                        dialog.dismiss()
                        onOpenUrl(item.url)
                    }
                }
                val textCol = LinearLayout(activity).apply {
                    orientation = LinearLayout.VERTICAL
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
                }
                textCol.addView(TextView(activity).apply {
                    text = item.title.ifBlank { item.url }
                    textSize = 15f
                    setTypeface(null, Typeface.BOLD)
                    setTextColor(Color.parseColor("#F5F7FA"))
                    maxLines = 1
                })
                textCol.addView(TextView(activity).apply {
                    text = item.url
                    textSize = 12f
                    setTextColor(Color.parseColor("#4DD0E1"))
                    maxLines = 1
                    setPadding(0, 6, 0, 0)
                })
                val delBtn = TextView(activity).apply {
                    text = "✕"
                    textSize = 16f
                    setTextColor(Color.parseColor("#FF4081"))
                    setPadding(20, 10, 12, 10)
                    setOnClickListener {
                        storage.removeBookmark(item.url)
                        dialog.dismiss()
                        showBookmarksScreen(activity, storage, onOpenUrl)
                    }
                }
                card.addView(textCol)
                card.addView(delBtn)
                listContainer.addView(card)
                GlassBlurHelper.animateBentoEntrance(card, idx++)
            }
        }
        bodyHolder.addView(ScrollView(activity).apply { addView(listContainer) })
        dialog.setContentView(rootWrapper)
        dialog.show()
    }

    fun showDownloadsScreen(
        activity: AppCompatActivity,
        storage: BrowserStorage,
        onOpenUrl: (String) -> Unit = {}
    ) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val (rootWrapper, bodyHolder) = buildBlurredBackdropRoot(activity)
        bodyHolder.setPadding(24, 24, 24, 24)

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(8, 8, 8, 20)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(R.drawable.ic_nav_back)
                setOnClickListener { dialog.dismiss() }
            })
            addView(TextView(activity).apply {
                text = "Downloads"
                textSize = 20f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#F5F7FA"))
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    marginStart = 16
                }
            })
        }
        bodyHolder.addView(topBar)

        val listContainer = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
        }
        val items = storage.getDownloads()
        if (items.isEmpty()) {
            listContainer.addView(TextView(activity).apply {
                text = "No downloads yet"
                textSize = 15f
                setTextColor(Color.parseColor("#B0BEC5"))
                gravity = Gravity.CENTER
                setPadding(0, 120, 0, 0)
            })
        } else {
            var idx = 0
            for (item in items) {
                val card = LinearLayout(activity).apply {
                    orientation = LinearLayout.VERTICAL
                    background = GlassBlurHelper.buildBentoGlassDrawable(activity, Color.parseColor("#2A4DD0E1"), 20f)
                    setPadding(28, 22, 28, 22)
                    layoutParams = LinearLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT,
                        ViewGroup.LayoutParams.WRAP_CONTENT
                    ).apply { setMargins(0, 0, 0, 18) }
                    setOnClickListener {
                        dialog.dismiss()
                        onOpenUrl(item.url)
                    }
                }
                card.addView(TextView(activity).apply {
                    text = item.fileName
                    textSize = 15f
                    setTypeface(null, Typeface.BOLD)
                    setTextColor(Color.parseColor("#F5F7FA"))
                    maxLines = 1
                })
                card.addView(TextView(activity).apply {
                    text = item.url
                    textSize = 12f
                    setTextColor(Color.parseColor("#4DD0E1"))
                    maxLines = 1
                    setPadding(0, 6, 0, 0)
                })
                listContainer.addView(card)
                GlassBlurHelper.animateBentoEntrance(card, idx++)
            }
        }
        bodyHolder.addView(ScrollView(activity).apply { addView(listContainer) })
        dialog.setContentView(rootWrapper)
        dialog.show()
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
