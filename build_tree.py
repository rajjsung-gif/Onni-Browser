#!/usr/bin/env python3
"""
File: build_tree.py
Project: Onni Browser (com.onni.browser)
Purpose: 100% self-contained generator creating a complete, zero-error Android
         Kotlin project (minSdk 24, targetSdk 34, Gradle Kotlin DSL, ViewBinding).
"""

from pathlib import Path

FILES: dict[str, str] = {
    "PROJECT_BLUEPRINT.md": """# Onni Browser — Project Blueprint
**Package:** `com.onni.browser`
**Language:** Kotlin
**Min SDK:** 24 (Android 7.0) | **Target SDK:** 34 (Android 14)

## Required Binary Assets
- `app/src/main/res/drawable/ic_onni_logo.png` (App launcher icon)
- `app/src/main/res/drawable/bg_splash.png` (Full-screen SplashActivity wallpaper)
- `app/src/main/res/drawable/bg_home.png` (Start Page background wallpaper)

## Architecture
- `SplashActivity`: Pure `#000000` background with full-screen `bg_splash` zoom-in reveal.
- `MainActivity`: Zero-peek full-width ViewPager2 (`isUserInputEnabled = false`) driven by `SwipeableBottomBar` fake-drag with smooth 280ms `DecelerateInterpolator` transitions, keyboard auto-popup suppression, full-screen WebView video (`onShowCustomView`), JS `OnniBridge` video watch-history tracking, ad/cookie/popup shield, and smart `onCreateWindow` confirmation prompt.
- `SwipeableBottomBar`: Custom `LinearLayout` overriding `onInterceptTouchEvent` for smooth horizontal tab swipes while keeping icon taps responsive.
- `SettingsActivity`: Full-screen dark-glass Settings page.
- `DialogsAndScreens`: Shield/Ad-Block page, Glass Menu, 2-column Tab Switcher, 2-page Dual History (`Site History` / `Watch History`), Bookmarks page, Downloads page, and 11-option Long-Press sheet.
- `BrowserStorage` & `TabModels`: Lightweight SharedPreferences + JSON persistence layer.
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
        versionName = "1.0.0"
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
}
""",

    "app/proguard-rules.pro": """# File: app/proguard-rules.pro
# Project: Onni Browser (com.onni.browser)
-keepclassmembers class com.onni.browser.** { *; }
""",

    ".github/workflows/build.yml": """name: Build Onni APK

on:
  push:
    branches: [ main, master ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Generate Project & Move Media
        run: |
          python3 build_tree.py
          echo "android.useAndroidX=true" >> gradle.properties
          echo "android.enableJetifier=true" >> gradle.properties
          mkdir -p app/src/main/res/drawable app/src/main/res/raw
          [ -f ic_onni_logo.png ] && cp ic_onni_logo.png app/src/main/res/drawable/
          [ -f bg_splash.png ] && cp bg_splash.png app/src/main/res/drawable/
          [ -f bg_home.png ] && cp bg_home.png app/src/main/res/drawable/
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 17
      - uses: gradle/actions/setup-gradle@v3
        with:
          gradle-version: '8.7'
      - name: Build Debug APK
        run: gradle assembleDebug --stacktrace
      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: Onni-Browser-APK
          path: app/build/outputs/apk/debug/app-debug.apk
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://android.com">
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
    <color name="onni_bg_dark">#141720</color>
    <color name="onni_bg_gap">#0D0F14</color>
    <color name="onni_surface_dark">#1A1F2C</color>
    <color name="onni_surface_elevated">#23293A</color>
    <color name="onni_accent_cyan">#4DD0E1</color>
    <color name="onni_accent_pink">#FF4081</color>
    <color name="onni_glass_bottom_bar">#88141824</color>
    <color name="onni_glass_pill">#B31E2433</color>
    <color name="onni_glass_stroke">#4DFFFFFF</color>
    <color name="onni_glass_top_border">#33FFFFFF</color>
    <color name="onni_glass_divider">#26FFFFFF</color>
    <color name="onni_text_primary">#F5F7FA</color>
    <color name="onni_text_secondary">#9AA5B8</color>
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
        <item name="android:backgroundDimAmount">0.55</item>
    </style>

    <style name="Widget.Onni.BottomSheet" parent="Widget.Material3.BottomSheet.Modal">
        <item name="backgroundTint">@android:color/transparent</item>
        <item name="elevation">0dp</item>
    </style>
</resources>
""",

    "app/src/main/res/drawable/bg_glass_pill.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="@color/onni_glass_pill" />
    <corners android:radius="28dp" />
    <stroke android:width="1dp" android:color="@color/onni_glass_stroke" />
</shape>
""",

    "app/src/main/res/drawable/bg_glass_bottom_bar.xml": """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://android.com">
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#88141824" />
        </shape>
    </item>
    <item android:gravity="top" android:height="1dp">
        <shape android:shape="rectangle">
            <solid android:color="#33FFFFFF" />
        </shape>
    </item>
</layer-list>
""",

    "app/src/main/res/drawable/bg_glass_card_item.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1E2330" />
    <corners android:radius="14dp" />
    <stroke android:width="1dp" android:color="#1FFFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_menu_tile.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1E2330" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_menu_glass_card.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#CC1A1F2C" />
    <corners android:radius="20dp" />
    <stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_popup_glass_card.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#F2252A38" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#33FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_preview_active.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1A202E" />
    <corners android:radius="16dp" />
    <stroke android:width="2dp" android:color="#4DD0E1" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_preview_inactive.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#1A202E" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_preview_gradient.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <gradient
        android:angle="135"
        android:startColor="#1E3A46"
        android:centerColor="#182734"
        android:endColor="#121822" />
    <corners android:bottomLeftRadius="14dp" android:bottomRightRadius="14dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_fab_teal_square.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#4F8A96" />
    <corners android:radius="16dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_pill_cyan_active.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#334DD0E1" />
    <corners android:radius="20dp" />
    <stroke android:width="1dp" android:color="#664DD0E1" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_card_rounded.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="#141720" />
    <corners android:radius="20dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_counter_badge.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="@android:color/transparent" />
    <corners android:radius="7dp" />
    <stroke android:width="1.8dp" android:color="#F5F7FA" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_active_border.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://android.com" android:shape="rectangle">
    <solid android:color="@color/onni_surface_dark" />
    <corners android:radius="8dp" />
    <stroke android:width="2dp" android:color="@color/onni_accent_cyan" />
</shape>
""",

    "app/src/main/res/drawable/ic_nav_back.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M15,5 L8,12 L15,19" />
</vector>
""",

    "app/src/main/res/drawable/ic_nav_home.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M4,10.5 L12,4 L20,10.5 V19.5 A1,1 0 0 1 19,20.5 H14.5 V14.5 H9.5 V20.5 H5 A1,1 0 0 1 4,19.5 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_nav_menu.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeWidth="2"
        android:pathData="M4,7 H20 M4,12 H20 M4,17 H20" />
</vector>
""",

    "app/src/main/res/drawable/ic_nav_download.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M12,4 V15 M8,11 L12,15 L16,11 M5,18.5 V19.5 H19 V18.5" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_trash.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#64B5F6"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M5,7 H19 M9,7 V4 H15 V7 M7,7 L8,20 H16 L17,7" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_hourglass.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#64B5F6"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M6,3 H18 M6,21 H18 M7,3 C7,8 12,10 12,12 C12,14 7,16 7,21 M17,3 C17,8 12,10 12,12 C12,14 17,16 17,21" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_bookmark.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#64B5F6"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M7,4 H17 V20 L12,16 L7,20 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_menu_gear.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#64B5F6"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M12,15 A3,3 0 1 0 12,9 A3,3 0 1 0 12,15 Z M19.4,15 A1.65,1.65 0 0 0 19.73,16.82 L19.79,16.88 A2,2 0 1 1 16.96,19.71 L16.9,19.65 A1.65,1.65 0 0 0 15.08,19.32 A1.65,1.65 0 0 0 14.08,20.83 V21 A2,2 0 1 1 10.08,21 V20.91 A1.65,1.65 0 0 0 9,19.4 A1.65,1.65 0 0 0 7.18,19.73 L7.12,19.79 A2,2 0 1 1 4.29,16.96 L4.35,16.9 A1.65,1.65 0 0 0 4.68,15.08 A1.65,1.65 0 0 0 3.17,14.08 H3 A2,2 0 1 1 3,10.08 H3.09 A1.65,1.65 0 0 0 4.6,9 A1.65,1.65 0 0 0 4.27,7.18 L4.21,7.12 A2,2 0 1 1 7.04,4.29 L7.1,4.35 A1.65,1.65 0 0 0 8.92,4.68 H9 A1.65,1.65 0 0 0 10,3.17 V3 A2,2 0 1 1 14,3 V3.09 A1.65,1.65 0 0 0 15.08,4.6 A1.65,1.65 0 0 0 16.9,4.27 L16.96,4.21 A2,2 0 1 1 19.79,7.04 L19.73,7.1 A1.65,1.65 0 0 0 19.4,8.92 V9 A1.65,1.65 0 0 0 20.91,10 H21 A2,2 0 1 1 21,14 H20.91 A1.65,1.65 0 0 0 19.4,15 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_shield.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#4DD0E1"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M12,3 L19,6 V12 C19,16.5 15.8,20.2 12,21.5 C8.2,20.2 5,16.5 5,12 V6 Z M9,12 L11,14 L15,10" />
</vector>
""",

    "app/src/main/res/drawable/ic_incognito.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.8"
        android:pathData="M3,11 H21 M6,11 L7.5,5 H16.5 L18,11 M7.5,17 A2.5,2.5 0 1 0 7.5,12 A2.5,2.5 0 1 0 7.5,17 Z M16.5,17 A2.5,2.5 0 1 0 16.5,12 A2.5,2.5 0 1 0 16.5,17 Z M10,14.5 H14" />
</vector>
""",

    "app/src/main/res/drawable/ic_power_exit.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#EF5350"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M12,3 V12 M7.05,6.05 A7,7 0 1 0 16.95,6.05" />
</vector>
""",

    "app/src/main/res/drawable/ic_video_play.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="22dp" android:height="22dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#F5F7FA" android:pathData="M8,5 L19,12 L8,19 Z" />
</vector>
""",

    "app/src/main/res/drawable/ic_empty_history_clock.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="92dp" android:height="92dp" android:viewportWidth="96" android:viewportHeight="96">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#7E57C2"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="4.5"
        android:pathData="M24,48 A24,24 0 1 1 48,72 C39,72 31,67 27,60 M24,36 V48 H36" />
    <path android:fillColor="@android:color/transparent" android:strokeColor="#B388FF"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="4.5"
        android:pathData="M48,34 V49 L58,56" />
</vector>
""",

    "app/src/main/res/drawable/ic_popup_checkbox.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="1.9"
        android:pathData="M5,5 H19 V19 H5 Z M8.5,12 L11,14.5 L15.5,9.5" />
</vector>
""",

    "app/src/main/res/drawable/ic_popup_list.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#F5F7FA"
        android:strokeLineCap="round" android:strokeWidth="2"
        android:pathData="M8,7 H20 M8,12 H20 M8,17 H20 M4,7 H4.1 M4,12 H4.1 M4,17 H4.1" />
</vector>
""",

    "app/src/main/res/drawable/ic_popup_close_all.xml": """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://android.com"
    android:width="20dp" android:height="20dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="@android:color/transparent" android:strokeColor="#EF5350"
        android:strokeLineCap="round" android:strokeLineJoin="round" android:strokeWidth="2"
        android:pathData="M5,7 H19 V19 H5 Z M9,10 L15,16 M15,10 L9,16" />
</vector>
""",

    "app/src/main/res/layout/activity_splash.xml": """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://android.com"
    xmlns:app="http://android.com"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#000000">

    <ImageView
        android:id="@+id/ivSplashLogo"
        android:layout_width="0dp"
        android:layout_height="0dp"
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
<FrameLayout xmlns:android="http://android.com"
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
            android:contentDescription="Home Wallpaper"
            android:scaleType="centerCrop"
            android:src="@drawable/bg_home" />

        <View
            android:id="@+id/startScrim"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:background="#4412151E" />

        <TextView
            android:id="@+id/tvStartHeaderTitle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="top|center_horizontal"
            android:layout_marginTop="44dp"
            android:letterSpacing="0.28"
            android:shadowColor="#80000000"
            android:shadowDx="0"
            android:shadowDy="2"
            android:shadowRadius="8"
            android:text="ONNI"
            android:textColor="#E6FFFFFF"
            android:textSize="22sp"
            android:textStyle="bold" />

        <EditText
            android:id="@+id/etStartSearch"
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:layout_gravity="center"
            android:layout_marginHorizontal="24dp"
            android:background="@drawable/bg_glass_pill"
            android:drawableStart="@android:drawable/ic_menu_search"
            android:drawablePadding="12dp"
            android:drawableTint="#4DD0E1"
            android:hint="Search in Google"
            android:imeOptions="actionSearch"
            android:inputType="text"
            android:maxLines="1"
            android:paddingHorizontal="20dp"
            android:singleLine="true"
            android:textColor="#F5F7FA"
            android:textColorHint="#9AA5B8"
            android:textSize="15sp" />
    </FrameLayout>

    <androidx.swiperefreshlayout.widget.SwipeRefreshLayout
        android:id="@+id/swipeRefreshLayout"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:paddingBottom="58dp"
        android:visibility="gone">

        <WebView
            android:id="@+id/webView"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:background="#141720" />
    </androidx.swiperefreshlayout.widget.SwipeRefreshLayout>
</FrameLayout>
""",
      "app/src/main/res/layout/activity_main.xml": """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://android.com"
    xmlns:app="http://android.com"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#141720">

    <androidx.constraintlayout.widget.ConstraintLayout
        android:id="@+id/mainRoot"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="#141720"
        android:descendantFocusability="beforeDescendants"
        android:focusable="true"
        android:focusableInTouchMode="true">

        <LinearLayout
            android:id="@+id/topUrlBar"
            android:layout_width="0dp"
            android:layout_height="52dp"
            android:background="#1A1F2C"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="12dp"
            android:visibility="gone"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toTopOf="parent">

            <EditText
                android:id="@+id/etTopUrl"
                android:layout_width="0dp"
                android:layout_height="38dp"
                android:layout_weight="1"
                android:background="@drawable/bg_glass_pill"
                android:hint="Search or enter URL"
                android:imeOptions="actionGo"
                android:inputType="textUri"
                android:maxLines="1"
                android:paddingHorizontal="16dp"
                android:singleLine="true"
                android:textColor="#F5F7FA"
                android:textColorHint="#9AA5B8"
                android:textSize="14sp" />

            <ImageButton
                android:id="@+id/btnReload"
                android:layout_width="40dp"
                android:layout_height="40dp"
                android:layout_marginStart="6dp"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:contentDescription="Reload"
                android:src="@android:drawable/ic_popup_sync"
                app:tint="#4DD0E1" />
        </LinearLayout>

        <ProgressBar
            android:id="@+id/pageProgressBar"
            style="?android:attr/progressBarStyleHorizontal"
            android:layout_width="0dp"
            android:layout_height="3dp"
            android:max="100"
            android:progressTint="#4DD0E1"
            android:visibility="gone"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@id/topUrlBar" />

        <androidx.viewpager2.widget.ViewPager2
            android:id="@+id/tabViewPager"
            android:layout_width="0dp"
            android:layout_height="0dp"
            android:background="#0D0F14"
            android:clipChildren="true"
            android:clipToPadding="true"
            android:paddingHorizontal="0dp"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@id/pageProgressBar" />

        <com.onni.browser.SwipeableBottomBar
            android:id="@+id/bottomNavBar"
            android:layout_width="0dp"
            android:layout_height="58dp"
            android:background="@drawable/bg_glass_bottom_bar"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="8dp"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent">

            <ImageButton
                android:id="@+id/btnBack"
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:contentDescription="Back"
                android:src="@drawable/ic_nav_back" />

            <ImageButton
                android:id="@+id/btnHome"
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:contentDescription="Home"
                android:src="@drawable/ic_nav_home" />

            <FrameLayout
                android:id="@+id/btnMenu"
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1"
                android:clickable="true"
                android:focusable="true"
                android:foreground="?attr/selectableItemBackgroundBorderless">

                <ImageView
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
                    android:backgroundTint="#FF4081" />
            </FrameLayout>

            <ImageButton
                android:id="@+id/btnDownloads"
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:contentDescription="Downloads"
                android:src="@drawable/ic_nav_download" />

            <FrameLayout
                android:id="@+id/btnTabs"
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1"
                android:clickable="true"
                android:focusable="true"
                android:foreground="?attr/selectableItemBackgroundBorderless">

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
    </androidx.constraintlayout.widget.ConstraintLayout>

    <FrameLayout
        android:id="@+id/fullscreenVideoContainer"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="#000000"
        android:visibility="gone" />
</FrameLayout>
""",

    "app/src/main/res/layout/dialog_glass_menu.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://android.com"
    xmlns:app="http://android.com"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="vertical"
    android:padding="14dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal">

        <LinearLayout
            android:id="@+id/tileClearHistory"
            android:layout_width="0dp"
            android:layout_height="84dp"
            android:layout_marginEnd="6dp"
            android:layout_weight="1"
            android:background="@drawable/bg_menu_tile"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="6dp">
            <ImageView android:layout_width="24dp" android:layout_height="24dp" android:src="@drawable/ic_menu_trash" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="6dp" android:gravity="center" android:text="Clear history"
                android:textColor="#F5F7FA" android:textSize="11sp" />
        </LinearLayout>

        <LinearLayout
            android:id="@+id/tileHistory"
            android:layout_width="0dp"
            android:layout_height="84dp"
            android:layout_marginHorizontal="3dp"
            android:layout_weight="1"
            android:background="@drawable/bg_menu_tile"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="6dp">
            <ImageView android:layout_width="24dp" android:layout_height="24dp" android:src="@drawable/ic_menu_hourglass" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="6dp" android:text="History"
                android:textColor="#F5F7FA" android:textSize="11sp" />
        </LinearLayout>

        <LinearLayout
            android:id="@+id/tileBookmarks"
            android:layout_width="0dp"
            android:layout_height="84dp"
            android:layout_marginHorizontal="3dp"
            android:layout_weight="1"
            android:background="@drawable/bg_menu_tile"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="6dp">
            <ImageView android:layout_width="24dp" android:layout_height="24dp" android:src="@drawable/ic_menu_bookmark" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="6dp" android:text="Bookmarks"
                android:textColor="#F5F7FA" android:textSize="11sp" />
        </LinearLayout>

        <LinearLayout
            android:id="@+id/tileSettings"
            android:layout_width="0dp"
            android:layout_height="84dp"
            android:layout_marginStart="6dp"
            android:layout_weight="1"
            android:background="@drawable/bg_menu_tile"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="6dp">
            <ImageView android:layout_width="24dp" android:layout_height="24dp" android:src="@drawable/ic_menu_gear" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="6dp" android:text="Settings"
                android:textColor="#F5F7FA" android:textSize="11sp" />
        </LinearLayout>
    </LinearLayout>

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="12dp"
        android:background="@drawable/bg_menu_glass_card"
        android:orientation="vertical"
        android:paddingHorizontal="6dp"
        android:paddingVertical="4dp">

        <LinearLayout
            android:id="@+id/rowNewPrivateTab"
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:background="?attr/selectableItemBackground"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="16dp">
            <ImageView android:layout_width="22dp" android:layout_height="22dp" android:src="@drawable/ic_incognito" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginStart="14dp" android:text="New private tab"
                android:textColor="#F5F7FA" android:textSize="15sp" />
        </LinearLayout>

        <View android:layout_width="match_parent" android:layout_height="1dp"
            android:layout_marginHorizontal="14dp" android:background="#26FFFFFF" />

        <LinearLayout
            android:id="@+id/rowShieldAdBlock"
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:background="?attr/selectableItemBackground"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="16dp">
            <ImageView android:layout_width="22dp" android:layout_height="22dp" android:src="@drawable/ic_shield" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginStart="14dp" android:text="Shield / Ad-Block"
                android:textColor="#4DD0E1" android:textSize="15sp" />
        </LinearLayout>

        <View android:layout_width="match_parent" android:layout_height="1dp"
            android:layout_marginHorizontal="14dp" android:background="#26FFFFFF" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="16dp">
            <ImageView android:layout_width="22dp" android:layout_height="22dp"
                android:src="@android:drawable/ic_menu_view" app:tint="#F5F7FA" />
            <TextView android:layout_width="0dp" android:layout_height="wrap_content"
                android:layout_marginStart="14dp" android:layout_weight="1"
                android:text="Desktop site" android:textColor="#F5F7FA" android:textSize="15sp" />
            <com.google.android.material.materialswitch.MaterialSwitch
                android:id="@+id/switchDesktopSite"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content" />
        </LinearLayout>

        <View android:layout_width="match_parent" android:layout_height="1dp"
            android:layout_marginHorizontal="14dp" android:background="#26FFFFFF" />

        <LinearLayout
            android:id="@+id/rowExit"
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:background="?attr/selectableItemBackground"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="16dp">
            <ImageView android:layout_width="22dp" android:layout_height="22dp" android:src="@drawable/ic_power_exit" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginStart="14dp" android:text="Exit"
                android:textColor="#EF5350" android:textSize="15sp" />
        </LinearLayout>
    </LinearLayout>
</LinearLayout>
""",

    "app/src/main/res/layout/dialog_tab_grid.xml": """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://android.com"
    xmlns:app="http://android.com"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#141720">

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
        android:clipChildren="true"
        android:clipToPadding="true"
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
                android:textColor="#4DD0E1"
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
                android:textColor="#9AA5B8"
                android:textSize="14sp" />
        </LinearLayout>
    </LinearLayout>
</androidx.constraintlayout.widget.ConstraintLayout>
""",

    "app/src/main/res/layout/activity_settings.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://android.com"
    android:id="@+id/settingsRoot"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#141720"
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
            android:text="Settings"
            android:textColor="#F5F7FA"
            android:textSize="20sp"
            android:textStyle="bold" />
    </LinearLayout>

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:paddingHorizontal="16dp"
        android:paddingBottom="28dp">
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical">

            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="12dp" android:layout_marginBottom="8dp"
                android:text="GENERAL" android:textColor="#4DD0E1" android:textSize="12sp" android:textStyle="bold" />
            <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
                android:background="@drawable/bg_menu_glass_card" android:orientation="vertical" android:padding="6dp">
                <LinearLayout android:id="@+id/rowSearchEngine" android:layout_width="match_parent" android:layout_height="54dp"
                    android:gravity="center_vertical" android:orientation="horizontal" android:paddingHorizontal="16dp">
                    <TextView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1"
                        android:text="Search Engine" android:textColor="#F5F7FA" android:textSize="15sp" />
                    <TextView android:id="@+id/tvSearchEngineValue" android:layout_width="wrap_content" android:layout_height="wrap_content"
                        android:text="Google" android:textColor="#4DD0E1" android:textSize="14sp" />
                </LinearLayout>
                <View android:layout_width="match_parent" android:layout_height="1dp" android:background="#26FFFFFF" />
                <TextView android:id="@+id/rowOpenShield" android:layout_width="match_parent" android:layout_height="54dp"
                    android:background="?attr/selectableItemBackground"
                    android:gravity="center_vertical" android:paddingHorizontal="16dp"
                    android:text="Shield / Ad-Block &amp; Pop-ups" android:textColor="#4DD0E1" android:textSize="15sp" />
                <View android:layout_width="match_parent" android:layout_height="1dp" android:background="#26FFFFFF" />
                <LinearLayout android:layout_width="match_parent" android:layout_height="54dp"
                    android:gravity="center_vertical" android:orientation="horizontal" android:paddingHorizontal="16dp">
                    <TextView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1"
                        android:text="Desktop Mode" android:textColor="#F5F7FA" android:textSize="15sp" />
                    <com.google.android.material.materialswitch.MaterialSwitch android:id="@+id/switchDesktopDefault"
                        android:layout_width="wrap_content" android:layout_height="wrap_content" />
                </LinearLayout>
            </LinearLayout>

            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="20dp" android:layout_marginBottom="8dp"
                android:text="APPEARANCE &amp; WALLPAPER" android:textColor="#4DD0E1" android:textSize="12sp" android:textStyle="bold" />
            <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
                android:background="@drawable/bg_menu_glass_card" android:orientation="vertical" android:padding="6dp">
                <LinearLayout android:id="@+id/rowThemeMode" android:layout_width="match_parent" android:layout_height="54dp"
                    android:gravity="center_vertical" android:orientation="horizontal" android:paddingHorizontal="16dp">
                    <TextView android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1"
                        android:text="Theme" android:textColor="#F5F7FA" android:textSize="15sp" />
                    <TextView android:id="@+id/tvThemeModeValue" android:layout_width="wrap_content" android:layout_height="wrap_content"
                        android:text="Dark Glass" android:textColor="#4DD0E1" android:textSize="14sp" />
                </LinearLayout>
            </LinearLayout>

            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="20dp" android:layout_marginBottom="8dp"
                android:text="YOUR LIBRARY" android:textColor="#4DD0E1" android:textSize="12sp" android:textStyle="bold" />
            <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
                android:background="@drawable/bg_menu_glass_card" android:orientation="vertical" android:padding="6dp">
                <TextView android:id="@+id/rowSearchHistory" android:layout_width="match_parent" android:layout_height="52dp"
                    android:gravity="center_vertical" android:paddingHorizontal="16dp" android:text="Site History"
                    android:textColor="#F5F7FA" android:textSize="15sp" />
                <View android:layout_width="match_parent" android:layout_height="1dp" android:background="#26FFFFFF" />
                <TextView android:id="@+id/rowVideoHistory" android:layout_width="match_parent" android:layout_height="52dp"
                    android:gravity="center_vertical" android:paddingHorizontal="16dp" android:text="Watch History"
                    android:textColor="#F5F7FA" android:textSize="15sp" />
                <View android:layout_width="match_parent" android:layout_height="1dp" android:background="#26FFFFFF" />
                <TextView android:id="@+id/rowBookmarks" android:layout_width="match_parent" android:layout_height="52dp"
                    android:gravity="center_vertical" android:paddingHorizontal="16dp" android:text="Bookmarks"
                    android:textColor="#F5F7FA" android:textSize="15sp" />
                <View android:layout_width="match_parent" android:layout_height="1dp" android:background="#26FFFFFF" />
                <TextView android:id="@+id/rowDownloads" android:layout_width="match_parent" android:layout_height="52dp"
                    android:gravity="center_vertical" android:paddingHorizontal="16dp" android:text="Downloads"
                    android:textColor="#F5F7FA" android:textSize="15sp" />
            </LinearLayout>

            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
                android:layout_marginTop="20dp" android:layout_marginBottom="8dp"
                android:text="PRIVACY &amp; DATA" android:textColor="#EF5350" android:textSize="12sp" android:textStyle="bold" />
            <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
                android:background="@drawable/bg_menu_glass_card" android:orientation="vertical" android:padding="6dp">
                <TextView android:id="@+id/rowClearHistory" android:layout_width="match_parent" android:layout_height="52dp"
                    android:gravity="center_vertical" android:paddingHorizontal="16dp" android:text="Clear History"
                    android:textColor="#F5F7FA" android:textSize="15sp" />
                <View android:layout_width="match_parent" android:layout_height="1dp" android:background="#26FFFFFF" />
                <TextView android:id="@+id/rowClearCache" android:layout_width="match_parent" android:layout_height="52dp"
                    android:gravity="center_vertical" android:paddingHorizontal="16dp" android:text="Clear Cache &amp; Cookies"
                    android:textColor="#EF5350" android:textSize="15sp" />
            </LinearLayout>
        </LinearLayout>
    </ScrollView>
</LinearLayout>
""",

    "app/src/main/java/com/onni/browser/TabModels.kt": """/**
 * File: app/src/main/java/com/onni/browser/TabModels.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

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

data class BrowserSettings(
    val adBlockerEnabled: Boolean = true,
    val cookieBlockerEnabled: Boolean = true,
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

    fun getSettings(): BrowserSettings = BrowserSettings(
        adBlockerEnabled = prefs.getBoolean(KEY_AD_BLOCK, true),
        cookieBlockerEnabled = prefs.getBoolean(KEY_COOKIE_BLOCK, true),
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
import android.util.AttributeSet
import android.view.MotionEvent
import android.view.ViewConfiguration
import android.widget.LinearLayout
import kotlin.math.abs

class SwipeableBottomBar @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : LinearLayout(context, attrs, defStyleAttr) {

    var onDragStart: (() -> Boolean)? = null
    var onDragBy: ((dx: Float) -> Unit)? = null
    var onDragEnd: ((totalDx: Float) -> Unit)? = null

    private val touchSlop = ViewConfiguration.get(context).scaledTouchSlop
    private var downX = 0f
    private var downY = 0f
    private var lastX = 0f
    private var isDragging = false

    override fun onInterceptTouchEvent(ev: MotionEvent): Boolean {
        when (ev.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                downX = ev.rawX
                downY = ev.rawY
                lastX = ev.rawX
                isDragging = false
            }
            MotionEvent.ACTION_MOVE -> {
                val dx = ev.rawX - downX
                val dy = ev.rawY - downY
                if (abs(dx) > touchSlop && abs(dx) > abs(dy)) {
                    isDragging = onDragStart?.invoke() ?: false
                    lastX = ev.rawX
                    return true
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                isDragging = false
            }
        }
        return super.onInterceptTouchEvent(ev)
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.actionMasked) {
            MotionEvent.ACTION_MOVE -> {
                if (!isDragging) {
                    val dx = event.rawX - downX
                    val dy = event.rawY - downY
                    if (abs(dx) > touchSlop && abs(dx) > abs(dy)) {
                        isDragging = onDragStart?.invoke() ?: false
                        lastX = event.rawX
                    }
                }
                if (isDragging) {
                    val step = event.rawX - lastX
                    lastX = event.rawX
                    onDragBy?.invoke(step)
                    return true
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                if (isDragging) {
                    val totalDx = event.rawX - downX
                    isDragging = false
                    onDragEnd?.invoke(totalDx)
                    return true
                }
            }
        }
        return true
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
import android.os.Bundle
import android.webkit.CookieManager
import android.webkit.WebStorage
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

        binding.switchDesktopDefault.isChecked = storage.getSettings().desktopModeDefault

        binding.btnSettingsBack.setOnClickListener { finish() }
        binding.rowOpenShield.setOnClickListener {
            setResult(RESULT_OK, Intent().putExtra("action", "shield"))
            finish()
        }
        binding.switchDesktopDefault.setOnCheckedChangeListener { _, checked ->
            storage.saveSettings(storage.getSettings().copy(desktopModeDefault = checked))
        }
        binding.rowSearchEngine.setOnClickListener {
            val engines = arrayOf("Google", "DuckDuckGo", "Bing")
            MaterialAlertDialogBuilder(this)
                .setTitle("Search Engine")
                .setItems(engines) { _, idx -> binding.tvSearchEngineValue.text = engines[idx] }
                .show()
        }
        binding.rowThemeMode.setOnClickListener {
            val themes = arrayOf("Dark Glass", "AMOLED Black")
            MaterialAlertDialogBuilder(this)
                .setTitle("Theme")
                .setItems(themes) { _, idx ->
                    binding.tvThemeModeValue.text = themes[idx]
                    binding.settingsRoot.setBackgroundColor(
                        if (idx == 1) Color.BLACK else Color.parseColor("#141720")
                    )
                }.show()
        }
        binding.rowSearchHistory.setOnClickListener {
            setResult(RESULT_OK, Intent().putExtra("action", "history"))
            finish()
        }
        binding.rowVideoHistory.setOnClickListener {
            setResult(RESULT_OK, Intent().putExtra("action", "video_history"))
            finish()
        }
        binding.rowBookmarks.setOnClickListener {
            setResult(RESULT_OK, Intent().putExtra("action", "bookmarks"))
            finish()
        }
        binding.rowDownloads.setOnClickListener {
            setResult(RESULT_OK, Intent().putExtra("action", "downloads"))
            finish()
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
}
""",

    "app/src/main/java/com/onni/browser/MainActivity.kt": r'''/**
 * File: app/src/main/java/com/onni/browser/MainActivity.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.animation.Animator
import android.animation.AnimatorListenerAdapter
import android.animation.ValueAnimator
import android.annotation.SuppressLint
import android.app.DownloadManager
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.content.pm.ActivityInfo
import android.graphics.Color
import android.net.Uri
import android.os.Bundle
import android.os.Environment
import android.os.Message
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.view.animation.DecelerateInterpolator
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
import androidx.core.content.ContextCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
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
    private var customVideoView: View? = null
    private var customViewCallback: WebChromeClient.CustomViewCallback? = null
    private var isEdgeAnimating = false

    private val settingsLauncher = registerForActivityResult(
        ActivityResultContracts.StartActivityForResult()
    ) { result ->
        if (result.resultCode == RESULT_OK) {
            when (result.data?.getStringExtra("action")) {
                "shield" -> DialogsAndScreens.showShieldScreen(this)
                "history" -> DialogsAndScreens.showDualHistoryDialog(this, startOnVideos = false)
                "video_history" -> DialogsAndScreens.showDualHistoryDialog(this, startOnVideos = true)
                "bookmarks" -> DialogsAndScreens.showBookmarksDialog(this)
                "downloads" -> DialogsAndScreens.showDownloadsDialog(this)
            }
        }
    }

    private val adDomains = setOf(
        "doubleclick.net", "googlesyndication.com", "googleadservices.com",
        "google.com", "youtube.com", "adnxs.com", "taboola.com",
        "outbrain.com", "popads.net", "propellerads.com", "googlesyndication.com"
    )

    inner class OnniJsBridge(private val tab: BrowserTab) {
        @JavascriptInterface
        fun onVideoPlayed(title: String?, url: String?) {
            val cleanUrl = (url ?: "").trim()
            if (cleanUrl.isNotBlank() && !tab.isPrivate && cleanUrl.startsWith("http")) {
                val cleanTitle = if (!title.isNullOrBlank()) title.trim() else tab.title.ifBlank { cleanUrl }
                runOnUiThread {
                    storage.addHistory(HistoryEntry(title = cleanTitle, url = cleanUrl, isVideo = true))
                }
            }
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        storage = BrowserStorage(this)
        if (normalTabs.isEmpty()) {
            normalTabs.add(BrowserTab(isDesktopMode = storage.getSettings().desktopModeDefault))
        }

        setupViewPager()
        setupTopBar()
        setupBottomBar()
        setupBottomBarSwipeGesture()
        setupBackNavigation()

        intent?.data?.toString()?.let { extUrl ->
            if (extUrl.startsWith("http")) {
                loadUrlInCurrentTab(extUrl)
            }
        }
        hideKeyboardAndClearFocus()
        updateChromeUI()
    }

    private fun hideKeyboardAndClearFocus() {
        val imm = getSystemService(Context.INPUT_METHOD_SERVICE) as InputMethodManager
        currentFocus?.let { focused ->
            imm.hideSoftInputFromWindow(focused.windowToken, 0)
            focused.clearFocus()
        }
        binding.etTopUrl.clearFocus()
        binding.mainRoot.requestFocus()
    }

    private fun enterFullscreenVideo(view: View, callback: WebChromeClient.CustomViewCallback) {
        if (customVideoView != null) {
            callback.onCustomViewHidden()
        } else {
            customVideoView = view
            customViewCallback = callback
            binding.fullscreenVideoContainer.removeAllViews()
            binding.fullscreenVideoContainer.addView(view)
            binding.fullscreenVideoContainer.visibility = View.VISIBLE
            binding.mainRoot.visibility = View.GONE
            requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
            WindowInsetsControllerCompat(window, window.decorView).let { controller ->
                controller.hide(WindowInsetsCompat.Type.systemBars())
                controller.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
            }
        }
    }

    private fun exitFullscreenVideo() {
        if (customVideoView != null) {
            binding.fullscreenVideoContainer.visibility = View.GONE
            binding.fullscreenVideoContainer.removeAllViews()
            binding.mainRoot.visibility = View.VISIBLE
            customVideoView = null
            customViewCallback?.onCustomViewHidden()
            customViewCallback = null
            requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED
            WindowInsetsControllerCompat(window, window.decorView).show(WindowInsetsCompat.Type.systemBars())
        }
    }

    private fun smoothScrollToTab(targetItem: Int, durationMs: Long = 280L) {
        val pager = binding.tabViewPager
        if (targetItem !in activeTabs.indices) {
            isEdgeAnimating = false
        } else {
            val distance = (targetItem - pager.currentItem) * pager.width
            if (distance == 0 || pager.width == 0) {
                pager.setCurrentItem(targetItem, false)
                isEdgeAnimating = false
            } else {
                val animator = ValueAnimator.ofInt(0, distance)
                var previousValue = 0
                animator.duration = durationMs
                animator.interpolator = DecelerateInterpolator(1.6f)
                animator.addUpdateListener { va ->
                    val currentValue = va.animatedValue as Int
                    val step = -(currentValue - previousValue).toFloat()
                    previousValue = currentValue
                    if (pager.isFakeDragging) {
                        pager.fakeDragBy(step)
                    }
                }
                animator.addListener(object : AnimatorListenerAdapter() {
                    override fun onAnimationStart(animation: Animator) {
                        pager.beginFakeDrag()
                    }
                    override fun onAnimationEnd(animation: Animator) {
                        if (pager.isFakeDragging) {
                            pager.endFakeDrag()
                        }
                        pager.post { pager.requestTransform() }
                        isEdgeAnimating = false
                        updateChromeUI()
                    }
                    override fun onAnimationCancel(animation: Animator) {
                        if (pager.isFakeDragging) {
                            pager.endFakeDrag()
                        }
                        isEdgeAnimating = false
                    }
                })
                animator.start()
            }
        }
    }

    private fun setupViewPager() {
        val gapPx = (12f * resources.displayMetrics.density)
        tabAdapter = TabPagerAdapter()
        binding.tabViewPager.adapter = tabAdapter
        binding.tabViewPager.offscreenPageLimit = 2
        binding.tabViewPager.isUserInputEnabled = false
        binding.tabViewPager.setBackgroundColor(Color.parseColor("#0D0F14"))

        binding.tabViewPager.setPageTransformer { page, position ->
            if (position == 0f) {
                page.scaleX = 1f
                page.scaleY = 1f
                page.translationX = 0f
                page.alpha = 1f
            } else {
                val absPos = abs(position).coerceAtMost(1f)
                val eased = DecelerateInterpolator().getInterpolation(absPos)
                val scale = 1f - (0.06f * eased)
                page.scaleX = scale
                page.scaleY = scale
                page.translationX = -position * gapPx
                page.alpha = 1f - (0.14f * eased)
            }
        }

        binding.tabViewPager.registerOnPageChangeCallback(object : ViewPager2.OnPageChangeCallback() {
            override fun onPageSelected(position: Int) {
                hideKeyboardAndClearFocus()
                updateChromeUI()
            }
        })
    }

    private fun setupBottomBarSwipeGesture() {
        var fakeDragging = false
        binding.bottomNavBar.onDragStart = {
            if (isEdgeAnimating) {
                false
            } else {
                hideKeyboardAndClearFocus()
                fakeDragging = binding.tabViewPager.beginFakeDrag()
                fakeDragging
            }
        }
        binding.bottomNavBar.onDragBy = { dx ->
            if (fakeDragging && !isEdgeAnimating) {
                binding.tabViewPager.fakeDragBy(dx)
            }
        }
        binding.bottomNavBar.onDragEnd = { totalDx ->
            if (fakeDragging) {
                binding.tabViewPager.endFakeDrag()
                fakeDragging = false
            }
            if (!isEdgeAnimating) {
                val current = binding.tabViewPager.currentItem
                val threshold = 110f
                if (totalDx < -threshold && current == activeTabs.lastIndex) {
                    isEdgeAnimating = true
                    createNewTab(isPrivate = isPrivateMode, switchTo = false, insertAtStart = false)
                    val newIndex = activeTabs.lastIndex
                    binding.tabViewPager.post { smoothScrollToTab(newIndex, 280L) }
                } else if (totalDx > threshold && current == 0) {
                    isEdgeAnimating = true
                    createNewTab(isPrivate = isPrivateMode, switchTo = false, insertAtStart = true)
                    binding.tabViewPager.setCurrentItem(1, false)
                    binding.tabViewPager.post { smoothScrollToTab(0, 280L) }
                }
            }
        }
    }

    private fun setupTopBar() {
        binding.etTopUrl.setOnEditorActionListener { v, actionId, _ ->
            if (actionId == EditorInfo.IME_ACTION_GO || actionId == EditorInfo.IME_ACTION_SEARCH) {
                val input = v.text.toString().trim()
                if (input.isNotEmpty()) {
                    hideKeyboardAndClearFocus()
                    loadUrlInCurrentTab(resolveUrl(input))
                }
                true
            } else {
                false
            }
        }
        binding.btnReload.setOnClickListener { currentWebView()?.reload() }
    }

    private fun setupBottomBar() {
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
            DialogsAndScreens.showDownloadsDialog(this)
        }
        binding.btnTabs.setOnClickListener {
            hideKeyboardAndClearFocus()
            DialogsAndScreens.showTabGridDialog(this)
        }
    }

    private fun setupBackNavigation() {
        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (customVideoView != null) {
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
        else -> "https://google.com{URLEncoder.encode(input, "UTF-8")}"
    }

    fun loadUrlInCurrentTab(url: String) {
        val tab = currentTab()
        if (tab != null) {
            tab.url = url
            tab.isStartPage = false
            tab.lastUpdated = System.currentTimeMillis()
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
        if (switchTo) {
            isPrivateMode = isPrivate
        }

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
                binding.tabViewPager.post { smoothScrollToTab(insertIndex, 280L) }
            }
        }
        updateChromeUI()
    }

    fun switchToTab(index: Int, privateList: Boolean) {
        if (isPrivateMode != privateList) {
            isPrivateMode = privateList
            if (isPrivateMode && privateTabs.isEmpty()) {
                privateTabs.add(BrowserTab(isPrivate = true))
            }
            tabAdapter.notifyDataSetChanged()
        }
        if (index in activeTabs.indices) {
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
            if (list.isEmpty()) {
                list.add(BrowserTab(isPrivate = privateList))
                if (privateList == isPrivateMode) {
                    tabAdapter.notifyDataSetChanged()
                }
            } else if (privateList == isPrivateMode) {
                tabAdapter.notifyItemRemoved(index)
            }
            binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
            updateChromeUI()
        }
    }

    fun closeAllTabs(privateList: Boolean) {
        val list = if (privateList) privateTabs else normalTabs
        list.forEach { webViewCache.remove(it.id)?.destroy() }
        list.clear()
        list.add(BrowserTab(isPrivate = privateList))
        if (privateList == isPrivateMode) {
            tabAdapter.notifyDataSetChanged()
        }
        binding.tabViewPager.post { binding.tabViewPager.requestTransform() }
        updateChromeUI()
    }

    fun toggleDesktopModeCurrentTab() {
        val tab = currentTab()
        if (tab != null) {
            tab.isDesktopMode = !tab.isDesktopMode
            currentWebView()?.let { wv ->
                wv.settings.userAgentString = if (tab.isDesktopMode) DESKTOP_UA else null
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
        if (!isStart && tab != null && !binding.etTopUrl.hasFocus()) {
            binding.etTopUrl.setText(tab.url)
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
            lower.contains("vimeo.com")
    }

    private fun injectVideoObserver(webView: WebView?) {
        val js = "(function(){" +
            "if(window.__onniVideoHooked)return;" +
            "window.__onniVideoHooked=true;" +
            "function bindVideo(v){" +
            "if(v.__onniBound)return;" +
            "v.__onniBound=true;" +
            "var handler=function(){" +
            "try{" +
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
            if (tab.isStartPage) {
                b.startPageContainer.visibility = View.VISIBLE
                b.swipeRefreshLayout.visibility = View.GONE
                b.ivHomeBackground.setImageResource(R.drawable.bg_home)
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
                b.swipeRefreshLayout.setColorSchemeColors(ContextCompat.getColor(this@MainActivity, R.color.onni_accent_cyan))
                b.swipeRefreshLayout.setProgressBackgroundColorSchemeColor(ContextCompat.getColor(this@MainActivity, R.color.onni_surface_elevated))

                val wv = b.webView
                webViewCache[tab.id] = wv
                val currentSettings = storage.getSettings()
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
                    userAgentString = if (tab.isDesktopMode) DESKTOP_UA else null
                    useWideViewPort = tab.isDesktopMode
                    loadWithOverviewMode = tab.isDesktopMode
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
                    override fun onPageFinished(view: WebView?, url: String?) {
                        b.swipeRefreshLayout.isRefreshing = false
                        binding.pageProgressBar.visibility = View.GONE
                        val loadedUrl = url ?: ""
                        if (loadedUrl.isNotBlank()) {
                            tab.url = loadedUrl
                            tab.title = view?.title ?: loadedUrl
                            if (!tab.isPrivate && loadedUrl.startsWith("http")) {
                                val isVid = isVideoUrl(loadedUrl)
                                storage.addHistory(HistoryEntry(title = tab.title, url = loadedUrl, isVideo = isVid))
                            }
                            injectVideoObserver(view)
                            if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                                updateChromeUI()
                            }
                        }
                    }
                }

                wv.webChromeClient = object : WebChromeClient() {
                    override fun onProgressChanged(view: WebView?, newProgress: Int) {
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            binding.pageProgressBar.visibility = if (newProgress in 1..99) View.VISIBLE else View.GONE
                            binding.pageProgressBar.progress = newProgress
                        }
                    }

                    override fun onShowCustomView(view: View?, callback: CustomViewCallback?) {
                        if (view != null && callback != null) {
                            enterFullscreenVideo(view, callback)
                        }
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
        private const val DESKTOP_UA =
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
    }
}
''',
    "app/src/main/java/com/onni/browser/DialogsAndScreens.kt": """/**
 * File: app/src/main/java/com/onni/browser/DialogsAndScreens.kt
 * Project: Onni Browser (com.onni.browser)
 */
package com.onni.browser

import android.app.Dialog
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.ColorDrawable
import android.net.Uri
import android.text.Editable
import android.text.TextUtils
import android.text.TextWatcher
import android.view.Gravity
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.ArrayAdapter
import android.widget.EditText
import android.widget.FrameLayout
import android.widget.ImageButton
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.ListView
import android.widget.PopupWindow
import android.widget.TextView
import android.widget.Toast
import androidx.recyclerview.widget.GridLayoutManager
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import androidx.viewpager2.widget.ViewPager2
import com.google.android.material.bottomsheet.BottomSheetDialog
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import com.google.android.material.materialswitch.MaterialSwitch
import com.onni.browser.databinding.DialogGlassMenuBinding
import com.onni.browser.databinding.DialogTabGridBinding

object DialogsAndScreens {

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

    fun showShieldScreen(activity: MainActivity) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.parseColor("#141720"))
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

        val s = activity.storage.getSettings()
        val content = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(32, 24, 32, 24)
        }

        fun addShieldCard(title: String, subtitle: String, checked: Boolean, onToggle: (Boolean) -> Unit) {
            val card = LinearLayout(activity).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                setBackgroundResource(R.drawable.bg_menu_glass_card)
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
                text = title
                textSize = 16f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#F5F7FA"))
            })
            texts.addView(TextView(activity).apply {
                text = subtitle
                textSize = 12f
                setTextColor(Color.parseColor("#4DD0E1"))
                setPadding(0, 6, 0, 0)
            })
            val sw = MaterialSwitch(activity).apply {
                isChecked = checked
                setOnCheckedChangeListener { _, isChecked -> onToggle(isChecked) }
            }
            card.addView(texts)
            card.addView(sw)
            content.addView(card)
        }

        addShieldCard("Ad Blocker", "${s.adsBlockedCount} ads blocked", s.adBlockerEnabled) { enabled ->
            activity.storage.saveSettings(activity.storage.getSettings().copy(adBlockerEnabled = enabled))
        }
        addShieldCard("Cookie Blocker", "Blocks third-party & tracking cookies", s.cookieBlockerEnabled) { enabled ->
            activity.storage.saveSettings(activity.storage.getSettings().copy(cookieBlockerEnabled = enabled))
        }
        addShieldCard("Pop-up & Redirect Blocker", "${s.popupsBlockedCount} pop-ups blocked", s.popupBlockerEnabled) { enabled ->
            activity.storage.saveSettings(activity.storage.getSettings().copy(popupBlockerEnabled = enabled))
        }
        addShieldCard("Ask before opening new tab", "Show confirmation prompt for auto-opened tabs", s.askBeforeNewTab) { enabled ->
            activity.storage.saveSettings(activity.storage.getSettings().copy(askBeforeNewTab = enabled))
        }

        root.addView(topBar)
        root.addView(content)
        dialog.setContentView(root)
        dialog.show()
    }

    private fun buildGlassCardRow(
        activity: MainActivity,
        titleText: String,
        subtitleText: String,
        subtitleColor: String,
        onClick: () -> Unit,
        onDelete: () -> Unit
    ): LinearLayout {
        val card = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setBackgroundResource(R.drawable.bg_glass_card_item)
            setPadding(32, 26, 18, 26)
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
            ).apply { setMargins(24, 10, 24, 10) }
            setOnClickListener { onClick() }
        }
        val texts = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        texts.addView(TextView(activity).apply {
            text = titleText.ifBlank { subtitleText }
            textSize = 15f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#F5F7FA"))
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
        })
        texts.addView(TextView(activity).apply {
            text = subtitleText
            textSize = 12f
            setTextColor(Color.parseColor(subtitleColor))
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
            setPadding(0, 6, 0, 0)
        })
        val btnDel = ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT)
            setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#9AA5B8"))
            setOnClickListener { onDelete() }
        }
        card.addView(texts)
        card.addView(btnDel)
        return card
    }

    private fun buildCenteredEmptyView(
        activity: MainActivity,
        iconRes: Int?,
        title: String,
        subtitle: String?
    ): LinearLayout {
        return LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            layoutParams = FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.MATCH_PARENT,
                Gravity.CENTER
            )
            if (iconRes != null) {
                addView(ImageView(activity).apply { setImageResource(iconRes) })
            }
            addView(TextView(activity).apply {
                text = title
                textSize = 18f
                textAlignment = View.TEXT_ALIGNMENT_CENTER
                gravity = Gravity.CENTER
                setTextColor(Color.parseColor("#F5F7FA"))
                setPadding(32, if (iconRes != null) 24 else 0, 32, 8)
                layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
            })
            if (subtitle != null) {
                addView(TextView(activity).apply {
                    text = subtitle
                    textSize = 13f
                    textAlignment = View.TEXT_ALIGNMENT_CENTER
                    gravity = Gravity.CENTER
                    setTextColor(Color.parseColor("#9AA5B8"))
                    setPadding(32, 0, 32, 0)
                    layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
                })
            }
        }
    }

    fun showLongPressContextSheet(activity: MainActivity, targetUrl: String) {
        val sheet = BottomSheetDialog(activity, R.style.Theme_Onni_GlassBottomSheet)
        val container = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundResource(R.drawable.bg_menu_glass_card)
            setPadding(24, 24, 24, 24)
        }
        container.addView(TextView(activity).apply {
            text = targetUrl
            maxLines = 2
            textSize = 13f
            setTextColor(Color.parseColor("#4DD0E1"))
            setPadding(16, 12, 16, 16)
        })
        val options = listOf(
            "Open" to { activity.loadUrlInCurrentTab(targetUrl) },
            "Open in new tab" to {
                activity.createNewTab(targetUrl, isPrivate = false, switchTo = false)
                Toast.makeText(activity, "Opened in background tab", Toast.LENGTH_SHORT).show()
            },
            "Open in background tab" to {
                activity.createNewTab(targetUrl, isPrivate = false, switchTo = false)
                Toast.makeText(activity, "Opened in background tab", Toast.LENGTH_SHORT).show()
            },
            "Open in new private tab" to { activity.createNewTab(targetUrl, isPrivate = true, switchTo = true) },
            "Copy link" to { activity.copyToClipboard("Link", targetUrl) },
            "Copy link text" to { activity.copyToClipboard("Link text", targetUrl) },
            "Download image" to { activity.downloadUrl(targetUrl) },
            "Show image" to { activity.loadUrlInCurrentTab(targetUrl) },
            "Copy image" to { activity.copyToClipboard("Image", targetUrl) },
            "Share image" to { activity.shareText(targetUrl) },
            "Search image" to {
                activity.createNewTab(
                    "https://google.com{java.net.URLEncoder.encode(targetUrl, "UTF-8")}",
                    isPrivate = false,
                    switchTo = true
                )
            }
        )
        container.addView(ListView(activity).apply {
            divider = ColorDrawable(Color.parseColor("#26FFFFFF"))
            dividerHeight = 1
            adapter = ArrayAdapter(activity, android.R.layout.simple_list_item_1, options.map { it.first })
            setOnItemClickListener { _, _, pos, _ ->
                options[pos].second.invoke()
                sheet.dismiss()
            }
        })
        sheet.setContentView(container)
        sheet.show()
    }

    fun showGlassMenuSheet(activity: MainActivity) {
        val sheet = BottomSheetDialog(activity, R.style.Theme_Onni_GlassBottomSheet)
        val b = DialogGlassMenuBinding.inflate(LayoutInflater.from(activity))
        b.switchDesktopSite.isChecked = activity.currentTab()?.isDesktopMode == true

        b.tileClearHistory.setOnClickListener {
            activity.storage.clearHistory()
            Toast.makeText(activity, "History cleared", Toast.LENGTH_SHORT).show()
            sheet.dismiss()
        }
        b.tileHistory.setOnClickListener {
            sheet.dismiss()
            showDualHistoryDialog(activity)
        }
        b.tileBookmarks.setOnClickListener {
            sheet.dismiss()
            showBookmarksDialog(activity)
        }
        b.tileSettings.setOnClickListener {
            sheet.dismiss()
            activity.openSettingsScreen()
        }
        b.rowNewPrivateTab.setOnClickListener {
            activity.createNewTab(isPrivate = true, switchTo = true)
            sheet.dismiss()
        }
        b.rowShieldAdBlock.setOnClickListener {
            sheet.dismiss()
            showShieldScreen(activity)
        }
        b.switchDesktopSite.setOnCheckedChangeListener { _, _ ->
            activity.toggleDesktopModeCurrentTab()
            sheet.dismiss()
        }
        b.rowExit.setOnClickListener {
            sheet.dismiss()
            activity.finishAffinity()
        }

        sheet.setContentView(b.root)
        sheet.show()
    }
      
    fun showTabGridDialog(activity: MainActivity) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val b = DialogTabGridBinding.inflate(LayoutInflater.from(activity))
        dialog.setContentView(b.root)

        var showingPrivate = activity.isPrivateMode
        var isGrid = true
        fun list() = if (showingPrivate) activity.privateTabs else activity.normalTabs

        lateinit var adapter: RecyclerView.Adapter<*>
        fun refreshModeUI() {
            if (!showingPrivate) {
                b.btnModeNormal.setBackgroundResource(R.drawable.bg_pill_cyan_active)
                b.tvModeNormal.setTextColor(Color.parseColor("#4DD0E1"))
                b.btnModePrivate.background = null
                b.tvModePrivate.setTextColor(Color.parseColor("#9AA5B8"))
            } else {
                b.btnModePrivate.setBackgroundResource(R.drawable.bg_pill_cyan_active)
                b.tvModePrivate.setTextColor(Color.parseColor("#4DD0E1"))
                b.btnModeNormal.background = null
                b.tvModeNormal.setTextColor(Color.parseColor("#9AA5B8"))
            }
            adapter.notifyDataSetChanged()
        }

        adapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
            override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): RecyclerView.ViewHolder {
                val card = LinearLayout(parent.context).apply {
                    orientation = LinearLayout.VERTICAL
                    layoutParams = RecyclerView.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 360)
                        .apply { setMargins(12, 12, 12, 12) }
                }
                val header = LinearLayout(parent.context).apply {
                    orientation = LinearLayout.HORIZONTAL
                    gravity = Gravity.CENTER_VERTICAL
                    setPadding(20, 12, 8, 12)
                }
                val title = TextView(parent.context).apply {
                    id = android.R.id.text1
                    maxLines = 1
                    textSize = 12f
                    setTextColor(Color.parseColor("#F5F7FA"))
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
                }
                val close = ImageButton(parent.context).apply {
                    id = android.R.id.button1
                    setBackgroundColor(Color.TRANSPARENT)
                    setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
                    setColorFilter(Color.parseColor("#9AA5B8"))
                }
                header.addView(title)
                header.addView(close)
                val body = FrameLayout(parent.context).apply {
                    setBackgroundResource(R.drawable.bg_tab_preview_gradient)
                    layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
                        .apply { setMargins(4, 0, 4, 4) }
                }
                body.addView(View(parent.context).apply {
                    setBackgroundColor(Color.parseColor("#66000000"))
                    layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 22, Gravity.BOTTOM)
                })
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
                holder.itemView.setOnClickListener {
                    activity.switchToTab(position, showingPrivate)
                    dialog.dismiss()
                }
                holder.itemView.findViewById<ImageButton>(android.R.id.button1).setOnClickListener {
                    activity.closeTab(position, showingPrivate)
                    notifyDataSetChanged()
                }
            }
        }

        b.rvTabGrid.layoutManager = GridLayoutManager(activity, 2)
        b.rvTabGrid.adapter = adapter
        b.btnModeNormal.setOnClickListener {
            showingPrivate = false
            refreshModeUI()
        }
        b.btnModePrivate.setOnClickListener {
            showingPrivate = true
            refreshModeUI()
        }
        b.fabNewTab.setOnClickListener {
            activity.createNewTab(isPrivate = showingPrivate, switchTo = true)
            dialog.dismiss()
        }
        b.btnTabMoreMenu.setOnClickListener { anchor ->
            val popupView = LinearLayout(activity).apply {
                orientation = LinearLayout.VERTICAL
                setBackgroundResource(R.drawable.bg_popup_glass_card)
                setPadding(16, 16, 16, 16)
            }
            val popup = PopupWindow(popupView, 480, ViewGroup.LayoutParams.WRAP_CONTENT, true)
            fun addRow(iconRes: Int, label: String, color: Int, onClick: () -> Unit) {
                val row = LinearLayout(activity).apply {
                    orientation = LinearLayout.HORIZONTAL
                    gravity = Gravity.CENTER_VERTICAL
                    setPadding(24, 28, 24, 28)
                    setOnClickListener {
                        popup.dismiss()
                        onClick()
                    }
                }
                row.addView(ImageView(activity).apply { setImageResource(iconRes) })
                row.addView(TextView(activity).apply {
                    text = label
                    textSize = 14f
                    setTextColor(color)
                    setPadding(28, 0, 0, 0)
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
                dialog.dismiss()
            }
            popup.showAsDropDown(anchor, -380, 10)
        }
        refreshModeUI()
        dialog.show()
    }

    fun showDualHistoryDialog(activity: MainActivity, startOnVideos: Boolean = false) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.parseColor("#141720"))
        }

        val tvHeaderTitle = TextView(activity).apply {
            text = if (startOnVideos) "Watch History" else "Site History"
            textSize = 19f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#F5F7FA"))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        }
        val searchBox = EditText(activity).apply {
            hint = "Search history..."
            visibility = View.GONE
            setBackgroundResource(R.drawable.bg_glass_pill)
            setTextColor(Color.parseColor("#F5F7FA"))
            setHintTextColor(Color.parseColor("#9AA5B8"))
            setPadding(40, 22, 40, 22)
        }

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 16, 16)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
                setColorFilter(Color.parseColor("#F5F7FA"))
                setOnClickListener { dialog.dismiss() }
            })
            addView(tvHeaderTitle)
            addView(ImageButton(activity).apply {
                setBackgroundColor(Color.TRANSPARENT)
                setImageResource(android.R.drawable.ic_menu_search)
                setColorFilter(Color.parseColor("#F5F7FA"))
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
                val items = activity.storage.getHistory(isVideoPage)
                    .filter { currentQuery.isBlank() || it.title.contains(currentQuery, true) || it.url.contains(currentQuery, true) }
                if (items.isEmpty()) {
                    frame.addView(buildCenteredEmptyView(
                        activity, R.drawable.ic_empty_history_clock, "No history",
                        if (isVideoPage) "Watched videos will appear here" else "Browsing history will appear here"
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
                                rowFrame.addView(buildGlassCardRow(
                                    activity, entry.title, entry.url,
                                    if (isVideoPage) "#FF4081" else "#4DD0E1",
                                    onClick = {
                                        activity.loadUrlInCurrentTab(entry.url)
                                        dialog.dismiss()
                                    },
                                    onDelete = {
                                        val remaining = activity.storage.getHistory(isVideoPage).filterNot { it.id == entry.id }
                                        activity.storage.clearHistory(isVideoPage)
                                        remaining.asReversed().forEach { activity.storage.addHistory(it) }
                                        historyPager.adapter?.notifyItemChanged(position)
                                    }
                                ))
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
            setBackgroundResource(R.drawable.bg_glass_bottom_bar)
            setPadding(24, 24, 24, 24)
        }
        val btnSites = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(44, 18, 44, 18)
            addView(ImageView(activity).apply { setImageResource(R.drawable.ic_menu_hourglass); layoutParams = LinearLayout.LayoutParams(44, 44) })
            addView(TextView(activity).apply { text = "History"; textSize = 13f; setPadding(16, 0, 0, 0); setTextColor(Color.parseColor("#F5F7FA")) })
        }
        val btnVideos = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(44, 18, 44, 18)
            addView(ImageView(activity).apply { setImageResource(R.drawable.ic_video_play); layoutParams = LinearLayout.LayoutParams(40, 40) })
            addView(TextView(activity).apply { text = "Video history"; textSize = 13f; setPadding(16, 0, 0, 0); setTextColor(Color.parseColor("#9AA5B8")) })
        }
        bottomBar.addView(btnSites)
        bottomBar.addView(View(activity).apply { layoutParams = LinearLayout.LayoutParams(24, 1) })
        bottomBar.addView(btnVideos)

        fun updateTabUI(pageIndex: Int) {
            val onVideos = pageIndex == 1
            tvHeaderTitle.text = if (onVideos) "Watch History" else "Site History"
            btnSites.setBackgroundResource(if (!onVideos) R.drawable.bg_pill_cyan_active else 0)
            btnVideos.setBackgroundResource(if (onVideos) R.drawable.bg_pill_cyan_active else 0)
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

        root.addView(topBar)
        root.addView(searchBox)
        root.addView(historyPager)
        root.addView(bottomBar)
        dialog.setContentView(root)
        dialog.show()
    }

    fun showBookmarksDialog(activity: MainActivity) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.parseColor("#141720"))
        }
        val contentFrame = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }
        val recycler = RecyclerView(activity).apply {
            layoutManager = LinearLayoutManager(activity)
            layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
        }
        val emptyView = buildCenteredEmptyView(activity, null, "No bookmarks yet", "Saved pages will appear here")
        contentFrame.addView(recycler)
        contentFrame.addView(emptyView)

        fun reload() {
            val items = activity.storage.getBookmarks()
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
                    frame.addView(buildGlassCardRow(
                        activity, entry.title, entry.url, "#4DD0E1",
                        onClick = {
                            activity.loadUrlInCurrentTab(entry.url)
                            dialog.dismiss()
                        },
                        onDelete = {
                            activity.storage.removeBookmark(entry.url)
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
            setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#F5F7FA"))
            setOnClickListener { dialog.dismiss() }
        })
        topBar.addView(TextView(activity).apply {
            text = "Bookmarks"
            textSize = 19f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#F5F7FA"))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        topBar.addView(TextView(activity).apply {
            text = "+ Add Current"
            textSize = 13f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#4DD0E1"))
            setPadding(24, 14, 24, 14)
            setBackgroundResource(R.drawable.bg_pill_cyan_active)
            setOnClickListener {
                activity.currentTab()?.takeIf { !it.isStartPage }?.let {
                    activity.storage.addBookmark(BookmarkEntry(title = it.title, url = it.url))
                    Toast.makeText(activity, "Bookmark added", Toast.LENGTH_SHORT).show()
                    reload()
                }
            }
        })

        root.addView(topBar)
        root.addView(contentFrame)
        reload()
        dialog.setContentView(root)
        dialog.show()
    }

    fun showDownloadsDialog(activity: MainActivity) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.parseColor("#141720"))
        }
        val contentFrame = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }
        val recycler = RecyclerView(activity).apply {
            layoutManager = LinearLayoutManager(activity)
            layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
        }
        val emptyView = buildCenteredEmptyView(activity, null, "No downloads yet", "Downloaded files will appear here")
        contentFrame.addView(recycler)
        contentFrame.addView(emptyView)

        fun reload() {
            val items = activity.storage.getDownloads()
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
                    frame.addView(buildGlassCardRow(
                        activity, entry.fileName, "Completed • ${entry.url}", "#9AA5B8",
                        onClick = {
                            try {
                                activity.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(entry.url)))
                            } catch (_: Exception) {
                                Toast.makeText(activity, entry.fileName, Toast.LENGTH_SHORT).show()
                            }
                        },
                        onDelete = {
                            activity.storage.removeDownload(entry.id)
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
            setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#F5F7FA"))
            setOnClickListener { dialog.dismiss() }
        })
        topBar.addView(TextView(activity).apply {
            text = "Downloads"
            textSize = 19f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#F5F7FA"))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        topBar.addView(TextView(activity).apply {
            text = "Clear"
            textSize = 13f
            setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#EF5350"))
            setPadding(20, 12, 20, 12)
            setOnClickListener {
                activity.storage.clearDownloads()
                reload()
                Toast.makeText(activity, "Downloads cleared", Toast.LENGTH_SHORT).show()
            }
        })

        root.addView(topBar)
        root.addView(contentFrame)
        reload()
        dialog.setContentView(root)
        dialog.show()
    }
}
""",
}


def fix_xml_namespaces(text: str) -> str:
    import re
    attrs = (
        "name|exported|noHistory|theme|configChanges|windowSoftInputMode|"
        "scheme|allowBackup|icon|roundIcon|label|supportsRtl|usesCleartextTraffic|"
        "hardwareAccelerated|maxSdkVersion|id|layout_width|layout_height|orientation|"
        "background|gravity|padding|paddingHorizontal|paddingVertical|paddingTop|"
        "paddingBottom|paddingStart|paddingEnd|margin|layout_margin|layout_marginTop|"
        "layout_marginBottom|layout_marginStart|layout_marginEnd|layout_marginHorizontal|"
        "layout_weight|layout_gravity|visibility|hint|imeOptions|inputType|maxLines|"
        "singleLine|textColor|textColorHint|textSize|textStyle|text|src|contentDescription|"
        "scaleType|scaleX|scaleY|alpha|clickable|focusable|focusableInTouchMode|"
        "descendantFocusability|clipToOutline|clipChildren|clipToPadding|letterSpacing|"
        "shadowColor|shadowDx|shadowDy|shadowRadius|drawableStart|drawablePadding|"
        "drawableTint|backgroundTint|foreground|elevation|checked|max|progressTint|"
        "shape|color|radius|width|height|angle|startColor|centerColor|endColor|"
        "bottomLeftRadius|bottomRightRadius|viewportWidth|viewportHeight|fillColor|"
        "strokeColor|strokeLineCap|strokeLineJoin|strokeWidth|pathData"
    )
    return re.sub(rf'(?<![:\w])({attrs})="', r'android:\1="', text)

def fix_xml_namespaces(text: str) -> str:
    import re
    attrs = (
        "name|exported|noHistory|theme|configChanges|windowSoftInputMode|"
        "scheme|allowBackup|icon|roundIcon|label|supportsRtl|usesCleartextTraffic|"
        "hardwareAccelerated|maxSdkVersion|id|layout_width|layout_height|orientation|"
        "background|gravity|padding|paddingHorizontal|paddingVertical|paddingTop|"
        "paddingBottom|paddingStart|paddingEnd|margin|layout_margin|layout_marginTop|"
        "layout_marginBottom|layout_marginStart|layout_marginEnd|layout_marginHorizontal|"
        "layout_weight|layout_gravity|visibility|hint|imeOptions|inputType|maxLines|"
        "singleLine|textColor|textColorHint|textSize|textStyle|text|src|contentDescription|"
        "scaleType|scaleX|scaleY|alpha|clickable|focusable|focusableInTouchMode|"
        "descendantFocusability|clipToOutline|clipChildren|clipToPadding|letterSpacing|"
        "shadowColor|shadowDx|shadowDy|shadowRadius|drawableStart|drawablePadding|"
        "drawableTint|backgroundTint|foreground|elevation|checked|max|progressTint|"
        "shape|color|radius|width|height|angle|startColor|centerColor|endColor|"
        "bottomLeftRadius|bottomRightRadius|viewportWidth|viewportHeight|fillColor|"
        "strokeColor|strokeLineCap|strokeLineJoin|strokeWidth|pathData"
    )
    return re.sub(rf'(?<![:\w])({attrs})="', r'android:\1="', text)


def fix_xml_namespaces(text: str) -> str:
    import re
    attrs = (
        "name|exported|noHistory|theme|configChanges|windowSoftInputMode|"
        "scheme|allowBackup|icon|roundIcon|label|supportsRtl|usesCleartextTraffic|"
        "hardwareAccelerated|maxSdkVersion|id|layout_width|layout_height|orientation|"
        "background|gravity|padding|paddingHorizontal|paddingVertical|paddingTop|"
        "paddingBottom|paddingStart|paddingEnd|margin|layout_margin|layout_marginTop|"
        "layout_marginBottom|layout_marginStart|layout_marginEnd|layout_marginHorizontal|"
        "layout_weight|layout_gravity|visibility|hint|imeOptions|inputType|maxLines|"
        "singleLine|textColor|textColorHint|textSize|textStyle|text|src|contentDescription|"
        "scaleType|scaleX|scaleY|alpha|clickable|focusable|focusableInTouchMode|"
        "descendantFocusability|clipToOutline|clipChildren|clipToPadding|letterSpacing|"
        "shadowColor|shadowDx|shadowDy|shadowRadius|drawableStart|drawablePadding|"
        "drawableTint|backgroundTint|foreground|elevation|checked|max|progressTint|"
        "shape|color|radius|width|height|angle|startColor|centerColor|endColor|"
        "bottomLeftRadius|bottomRightRadius|viewportWidth|viewportHeight|fillColor|"
        "strokeColor|strokeLineCap|strokeLineJoin|strokeWidth|pathData"
    )
    return re.sub(rf'(?<![:\w])({attrs})="', r'android:\1="', text)


def main() -> None:
    root = Path.cwd()
    for rel_path, content in FILES.items():
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        needs_ns = rel_path.endswith(".xml") and "/values/" not in rel_path
        final_text = fix_xml_namespaces(content) if needs_ns else content
        target.write_text(final_text, encoding="utf-8")
        print(f"Created: {rel_path}")
    (root / "app/src/main/res/raw").mkdir(parents=True, exist_ok=True)
    (root / "app/src/main/res/drawable").mkdir(parents=True, exist_ok=True)
    print(f"\nDone! Generated {len(FILES)} files.")


if __name__ == "__main__":
    main()
