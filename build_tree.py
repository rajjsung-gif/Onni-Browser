#!/usr/bin/env python3
"""
File: build_tree.py
Project: Onni Browser (com.onni.browser)
Purpose: Single-file generator that creates the complete Onni Browser Android
         project directory tree and writes every Kotlin, XML, Gradle, Markdown,
         and GitHub Actions file in full using UTF-8 encoding.
"""

from pathlib import Path

FILES: dict[str, str] = {
    "PROJECT_BLUEPRINT.md": """# Onni Browser — Project Blueprint
**Package:** `com.onni.browser`  
**Language:** Kotlin  
**Min SDK:** 24 (Android 7.0) | **Target SDK:** 34 (Android 14)  

## 1. Architecture Overview
Onni uses a modular, single-Activity architecture designed to keep UI rendering fast, memory usage low, and WebView lifecycle management leak-free.

- **`ui/`**: Contains `MainActivity` and custom view adapters (e.g., tab switcher `RecyclerView` adapter, onboarding/start page `ViewPager2` adapter).
- **`engine/`**: Will house the custom `WebView` wrapper, `WebChromeClient`, and `WebViewClient` implementations (handling ad/tracker filtering, JS injection, SSL errors, and file downloads).
- **`data/`**: Local persistence layer for bookmarks, browsing history, and active tab state.
- **`media/`**: Handles the ambient animated background (`bg_anime_loop.mp4`) using a lifecycle-aware `VideoView` / `MediaPlayer` setup that automatically pauses when the app moves to the background or a web page is actively fullscreen.

## 2. Required Assets & Locations
Before compiling, make sure the following custom assets are placed in their exact resource directories:
- **App Launcher & Brand Logo:** `app/src/main/res/drawable/ic_onni_logo.png`
  - *Recommended:* 512x512 px PNG with transparent background.
- **Start Page / Ambient Background Video:** `app/src/main/res/raw/bg_anime_loop.mp4`
  - *Recommended:* H.264 encoded MP4, 720p or 1080p, no audio track (or muted in code), seamless loop under 5 MB to keep APK size light.

## 3. Debugging Notes
- **Cleartext HTTP Traffic:** Enabled in `AndroidManifest.xml` (`usesCleartextTraffic="true"`) so local router IPs (`http://192.168.x.x`) and legacy sites load during personal use.
- **Scoped Storage (Android 13+):** The manifest requests both legacy `READ/WRITE_EXTERNAL_STORAGE` (capped at SDK 32) and modern `READ_MEDIA_*` permissions so downloads work reliably across API 24–34.
- **CI/CD Builds:** Push to `main` (or trigger manually via `workflow_dispatch`) to automatically compile `app-debug.apk` via GitHub Actions. Download the APK from the **Actions -> Artifacts** tab.
""",

    "settings.gradle.kts": """/**
 * File: settings.gradle.kts
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Configures plugin and dependency resolution repositories and registers
 *          the root project name and included Gradle modules.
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
 * Purpose: Declares shared Gradle plugin versions for all sub-modules without
 *          applying them directly at the root level.
 */

plugins {
    id("com.android.application") version "8.5.2" apply false
    id("org.jetbrains.kotlin.android") version "2.0.20" apply false
}
""",

    "app/build.gradle.kts": """/**
 * File: app/build.gradle.kts
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Defines Android SDK targets, ViewBinding configuration, build types,
 *          Java/Kotlin compatibility, and core UI/AndroidX dependencies for the
 *          Onni browser module.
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
    // Core AndroidX & Compatibility
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.constraintlayout:constraintlayout:2.1.4")

    // Material 3 Design System
    implementation("com.google.android.material:material:1.12.0")

    // Browser UI Components (Tabs, Start Page Pager, Pull-to-Refresh)
    implementation("androidx.recyclerview:recyclerview:1.3.2")
    implementation("androidx.viewpager2:viewpager2:1.1.0")
    implementation("androidx.swiperefreshlayout:swiperefreshlayout:1.1.0")

    // Lifecycle & WebView Support
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.6")
    implementation("androidx.webkit:webkit:1.11.0")
}
""",

    "app/proguard-rules.pro": """# File: app/proguard-rules.pro
# Project: Onni Browser (com.onni.browser)
# Purpose: Placeholder ProGuard/R8 rules file referenced by app/build.gradle.kts.

-keepclassmembers class com.onni.browser.** { *; }
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/AndroidManifest.xml
  Project: Onni Browser (com.onni.browser)
  Purpose: Declares permissions, applies @style/Theme.Onni, registers
           SplashActivity as the LAUNCHER entry point, and configures
           MainActivity for web browsing and external http/https links.
-->
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <!-- Network & Connectivity -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />

    <!-- Legacy Storage Permissions (Android 12 and below) -->
    <uses-permission
        android:name="android.permission.READ_EXTERNAL_STORAGE"
        android:maxSdkVersion="32" />
    <uses-permission
        android:name="android.permission.WRITE_EXTERNAL_STORAGE"
        android:maxSdkVersion="29" />

    <!-- Scoped Media Permissions (Android 13+) -->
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

        <!-- Animated Cold-Start Splash Screen -->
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

        <!-- Main Browser Host -->
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|screenLayout|keyboardHidden"
            android:windowSoftInputMode="adjustResize">

            <intent-filter>
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="android.intent.category.BROWSABLE" />
                <data android:scheme="http" />
                <data android:scheme="https" />
            </intent-filter>
        </activity>

    </application>

</manifest>
""",

    ".github/workflows/build.yml": """# File: .github/workflows/build.yml
# Project: Onni Browser (com.onni.browser)
# Purpose: GitHub Actions CI pipeline that sets up Java 17 and Gradle, compiles
#          the debug APK (assembleDebug), and uploads app-debug.apk as a
#          downloadable workflow artifact.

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

    "app/src/main/res/values/colors.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/values/colors.xml
  Project: Onni Browser (com.onni.browser)
  Purpose: Central color palette featuring the deep #12151E dark surface,
           #4DD0E1 cyan and #FF4081 pink accents, and translucent glass tints.
-->
<resources>
    <color name="onni_bg_dark">#12151E</color>
    <color name="onni_surface_dark">#1A1F2C</color>
    <color name="onni_surface_elevated">#23293A</color>
    <color name="onni_accent_cyan">#4DD0E1</color>
    <color name="onni_accent_pink">#FF4081</color>

    <color name="onni_glass_fill">#991A1F2C</color>
    <color name="onni_glass_pill">#B31E2433</color>
    <color name="onni_glass_stroke">#4DFFFFFF</color>
    <color name="onni_glass_divider">#26FFFFFF</color>

    <color name="onni_text_primary">#F5F7FA</color>
    <color name="onni_text_secondary">#9AA5B8</color>
    <color name="onni_private_accent">#B388FF</color>
    <color name="onni_danger">#FF5252</color>
</resources>
""",

    "app/src/main/res/values/styles.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/values/styles.xml
  Project: Onni Browser (com.onni.browser)
  Purpose: Defines the main Material3 dark theme, transparent edge-to-edge bars,
           and reusable glass bottom-sheet / dialog styling for Onni.
-->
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
<!--
  File: app/src/main/res/drawable/bg_glass_pill.xml
  Purpose: Frosted-glass pill container for the Start Page search bar & toggles.
-->
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="@color/onni_glass_pill" />
    <corners android:radius="28dp" />
    <stroke
        android:width="1dp"
        android:color="@color/onni_glass_stroke" />
</shape>
""",

    "app/src/main/res/drawable/bg_glass_card.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/drawable/bg_glass_card.xml
  Purpose: Rounded translucent card for glass bottom sheets, menus, and popups.
-->
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#D9181D29" />
    <corners android:radius="20dp" />
    <stroke
        android:width="1dp"
        android:color="@color/onni_glass_stroke" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_active_border.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/drawable/bg_tab_active_border.xml
  Purpose: Glowing cyan border for the active tab card in the 2-column tab grid.
-->
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="@color/onni_surface_dark" />
    <corners android:radius="16dp" />
    <stroke
        android:width="2.5dp"
        android:color="@color/onni_accent_cyan" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_inactive_border.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/drawable/bg_tab_inactive_border.xml
  Purpose: Subtle border for inactive tab cards in the 2-column tab grid.
-->
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="@color/onni_surface_dark" />
    <corners android:radius="16dp" />
    <stroke
        android:width="1dp"
        android:color="@color/onni_glass_divider" />
</shape>
""",

    "app/src/main/res/layout/activity_splash.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/layout/activity_splash.xml
  Project: Onni Browser (com.onni.browser)
  Purpose: Dark minimal splash canvas displaying @drawable/ic_onni_logo centered
           for the smooth zoom-in and fade reveal transition into MainActivity.
-->
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/onni_bg_dark">

    <LinearLayout
        android:id="@+id/splashBrandContainer"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:gravity="center_horizontal"
        android:orientation="vertical"
        android:alpha="0"
        android:scaleX="0.72"
        android:scaleY="0.72">

        <ImageView
            android:id="@+id/ivSplashLogo"
            android:layout_width="112dp"
            android:layout_height="112dp"
            android:contentDescription="Onni Logo"
            android:src="@drawable/ic_onni_logo" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:letterSpacing="0.18"
            android:text="ONNI"
            android:textColor="@color/onni_text_primary"
            android:textSize="22sp"
            android:textStyle="bold" />
    </LinearLayout>
</FrameLayout>
""",

    "app/src/main/res/layout/activity_main.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/layout/activity_main.xml
  Project: Onni Browser (com.onni.browser)
  Purpose: Main browser layout housing the top dark URL bar, the Aloha-style
           horizontal ViewPager2 tab pager, and the 5-icon translucent bottom bar
           (Back, Home, Menu with pink notification dot, Downloads, Tab Counter).
-->
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/onni_bg_dark">

    <!-- Top Dark URL Bar (shown when viewing a web page) -->
    <LinearLayout
        android:id="@+id/topUrlBar"
        android:layout_width="0dp"
        android:layout_height="52dp"
        android:background="@color/onni_surface_dark"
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
            android:textColor="@color/onni_text_primary"
            android:textColorHint="@color/onni_text_secondary"
            android:textSize="14sp" />

        <ImageButton
            android:id="@+id/btnReload"
            android:layout_width="40dp"
            android:layout_height="40dp"
            android:layout_marginStart="6dp"
            android:background="?attr/selectableItemBackgroundBorderless"
            android:contentDescription="Reload"
            android:src="@android:drawable/ic_popup_sync"
            app:tint="@color/onni_accent_cyan" />
    </LinearLayout>

    <!-- Thin Cyan Page Progress Indicator -->
    <ProgressBar
        android:id="@+id/pageProgressBar"
        style="?android:attr/progressBarStyleHorizontal"
        android:layout_width="0dp"
        android:layout_height="3dp"
        android:max="100"
        android:progressTint="@color/onni_accent_cyan"
        android:visibility="gone"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@id/topUrlBar" />

    <!-- Horizontal Aloha-style Tab ViewPager2 -->
    <androidx.viewpager2.widget.ViewPager2
        android:id="@+id/tabViewPager"
        android:layout_width="0dp"
        android:layout_height="0dp"
        android:background="@color/onni_bg_dark"
        app:layout_constraintBottom_toTopOf="@id/bottomNavBar"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@id/pageProgressBar" />

    <!-- 5-Icon Translucent Bottom Bar -->
    <LinearLayout
        android:id="@+id/bottomNavBar"
        android:layout_width="0dp"
        android:layout_height="58dp"
        android:background="#E6141824"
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
            android:src="@android:drawable/ic_media_previous"
            app:tint="@color/onni_text_primary" />

        <ImageButton
            android:id="@+id/btnHome"
            android:layout_width="0dp"
            android:layout_height="match_parent"
            android:layout_weight="1"
            android:background="?attr/selectableItemBackgroundBorderless"
            android:contentDescription="Home"
            android:src="@android:drawable/ic_menu_compass"
            app:tint="@color/onni_text_primary" />

        <!-- Menu Icon with Pink Notification Dot -->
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
                android:src="@android:drawable/ic_menu_more"
                app:tint="@color/onni_text_primary" />

            <View
                android:id="@+id/menuPinkDot"
                android:layout_width="8dp"
                android:layout_height="8dp"
                android:layout_gravity="center"
                android:layout_marginStart="11dp"
                android:layout_marginBottom="10dp"
                android:background="@drawable/bg_glass_pill"
                android:backgroundTint="@color/onni_accent_pink" />
        </FrameLayout>

        <ImageButton
            android:id="@+id/btnDownloads"
            android:layout_width="0dp"
            android:layout_height="match_parent"
            android:layout_weight="1"
            android:background="?attr/selectableItemBackgroundBorderless"
            android:contentDescription="Downloads"
            android:src="@android:drawable/stat_sys_download_done"
            app:tint="@color/onni_text_primary" />

        <!-- Tab Counter Pill -->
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
                android:layout_width="26dp"
                android:layout_height="26dp"
                android:layout_gravity="center"
                android:background="@drawable/bg_tab_inactive_border"
                android:gravity="center"
                android:text="1"
                android:textColor="@color/onni_text_primary"
                android:textSize="12sp"
                android:textStyle="bold" />
        </FrameLayout>
    </LinearLayout>

</androidx.constraintlayout.widget.ConstraintLayout>
""",

    "app/src/main/res/layout/item_browser_tab.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/layout/item_browser_tab.xml
  Project: Onni Browser (com.onni.browser)
  Purpose: Single page inside the horizontal ViewPager2 tab switcher. Contains
           either the looping muted VideoView Start Page with frosted-glass
           search bar OR the active SwipeRefreshLayout + WebView browser canvas.
-->
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/onni_bg_dark">

    <!-- START PAGE: Full-screen looping muted VideoView + Glass Search Pill -->
    <FrameLayout
        android:id="@+id/startPageContainer"
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <VideoView
            android:id="@+id/bgVideoView"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_gravity="center" />

        <View
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:background="#6612151E" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_gravity="center"
            android:gravity="center_horizontal"
            android:orientation="vertical"
            android:paddingHorizontal="24dp">

            <ImageView
                android:layout_width="76dp"
                android:layout_height="76dp"
                android:contentDescription="Onni Logo"
                android:src="@drawable/ic_onni_logo" />

            <TextView
                android:id="@+id/tvStartBadge"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:letterSpacing="0.16"
                android:text="ONNI"
                android:textColor="@color/onni_text_primary"
                android:textSize="20sp"
                android:textStyle="bold" />

            <EditText
                android:id="@+id/etStartSearch"
                android:layout_width="match_parent"
                android:layout_height="52dp"
                android:layout_marginTop="24dp"
                android:background="@drawable/bg_glass_pill"
                android:drawableStart="@android:drawable/ic_menu_search"
                android:drawablePadding="12dp"
                android:drawableTint="@color/onni_accent_cyan"
                android:hint="Search in Google"
                android:imeOptions="actionSearch"
                android:inputType="text"
                android:maxLines="1"
                android:paddingHorizontal="20dp"
                android:singleLine="true"
                android:textColor="@color/onni_text_primary"
                android:textColorHint="@color/onni_text_secondary"
                android:textSize="15sp" />
        </LinearLayout>
    </FrameLayout>

    <!-- WEB BROWSING: Custom Cyan Pull-to-Refresh + WebView -->
    <androidx.swiperefreshlayout.widget.SwipeRefreshLayout
        android:id="@+id/swipeRefreshLayout"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:visibility="gone">

        <WebView
            android:id="@+id/webView"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:background="@color/onni_bg_dark" />
    </androidx.swiperefreshlayout.widget.SwipeRefreshLayout>

</FrameLayout>
""",

    "app/src/main/res/layout/dialog_glass_menu.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/layout/dialog_glass_menu.xml
  Purpose: Bottom Glass Menu sheet with 4 top quick tiles (Clear history, History,
           Bookmarks, Settings) and bottom glass card (New private tab, Desktop
           site switch, Exit).
-->
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="vertical"
    android:padding="14dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@drawable/bg_glass_card"
        android:orientation="horizontal"
        android:padding="10dp">

        <TextView
            android:id="@+id/tileClearHistory"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:drawablePadding="6dp"
            android:gravity="center"
            android:paddingVertical="10dp"
            android:text="Clear"
            android:textColor="@color/onni_text_primary"
            android:textSize="12sp"
            app:drawableTint="@color/onni_accent_pink"
            app:drawableTopCompat="@android:drawable/ic_menu_delete" />

        <TextView
            android:id="@+id/tileHistory"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:drawablePadding="6dp"
            android:gravity="center"
            android:paddingVertical="10dp"
            android:text="History"
            android:textColor="@color/onni_text_primary"
            android:textSize="12sp"
            app:drawableTint="@color/onni_accent_cyan"
            app:drawableTopCompat="@android:drawable/ic_menu_recent_history" />

        <TextView
            android:id="@+id/tileBookmarks"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:drawablePadding="6dp"
            android:gravity="center"
            android:paddingVertical="10dp"
            android:text="Bookmarks"
            android:textColor="@color/onni_text_primary"
            android:textSize="12sp"
            app:drawableTint="@color/onni_accent_cyan"
            app:drawableTopCompat="@android:drawable/btn_star_big_on" />

        <TextView
            android:id="@+id/tileSettings"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:drawablePadding="6dp"
            android:gravity="center"
            android:paddingVertical="10dp"
            android:text="Settings"
            android:textColor="@color/onni_text_primary"
            android:textSize="12sp"
            app:drawableTint="@color/onni_accent_cyan"
            app:drawableTopCompat="@android:drawable/ic_menu_preferences" />
    </LinearLayout>

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="10dp"
        android:background="@drawable/bg_glass_card"
        android:orientation="vertical"
        android:padding="6dp">

        <TextView
            android:id="@+id/rowNewPrivateTab"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:gravity="center_vertical"
            android:paddingHorizontal="16dp"
            android:text="New private tab"
            android:textColor="@color/onni_private_accent"
            android:textSize="15sp" />

        <View
            android:layout_width="match_parent"
            android:layout_height="1dp"
            android:background="@color/onni_glass_divider" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="16dp">

            <TextView
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:text="Desktop site"
                android:textColor="@color/onni_text_primary"
                android:textSize="15sp" />

            <com.google.android.material.materialswitch.MaterialSwitch
                android:id="@+id/switchDesktopSite"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content" />
        </LinearLayout>

        <View
            android:layout_width="match_parent"
            android:layout_height="1dp"
            android:background="@color/onni_glass_divider" />

        <TextView
            android:id="@+id/rowExit"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:gravity="center_vertical"
            android:paddingHorizontal="16dp"
            android:text="Exit"
            android:textColor="@color/onni_danger"
            android:textSize="15sp" />
    </LinearLayout>
</LinearLayout>
""",

    "app/src/main/res/layout/dialog_tab_grid.xml": """<?xml version="1.0" encoding="utf-8"?>
<!--
  File: app/src/main/res/layout/dialog_tab_grid.xml
  Purpose: 2-column Tab Grid screen with Normal/Private switcher, top-right
           3-dot glass popup trigger, RecyclerView, and floating '+' button.
-->
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/onni_bg_dark">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical">

        <!-- Header: Normal/Private Toggle + 3-dot Menu -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="14dp">

            <TextView
                android:id="@+id/btnModeNormal"
                android:layout_width="wrap_content"
                android:layout_height="34dp"
                android:background="@drawable/bg_glass_pill"
                android:gravity="center"
                android:paddingHorizontal="18dp"
                android:text="Normal"
                android:textColor="@color/onni_accent_cyan"
                android:textSize="13sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/btnModePrivate"
                android:layout_width="wrap_content"
                android:layout_height="34dp"
                android:layout_marginStart="8dp"
                android:background="@drawable/bg_glass_pill"
                android:gravity="center"
                android:paddingHorizontal="18dp"
                android:text="Private"
                android:textColor="@color/onni_text_secondary"
                android:textSize="13sp" />

            <View
                android:layout_width="0dp"
                android:layout_height="1dp"
                android:layout_weight="1" />

            <ImageButton
                android:id="@+id/btnTabMoreMenu"
                android:layout_width="40dp"
                android:layout_height="40dp"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:contentDescription="More options"
                android:src="@android:drawable/ic_menu_more"
                app:tint="@color/onni_text_primary" />
        </LinearLayout>

        <androidx.recyclerview.widget.RecyclerView
            android:id="@+id/rvTabGrid"
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_weight="1"
            android:clipToPadding="false"
            android:padding="10dp" />
    </LinearLayout>

    <com.google.android.material.floatingactionbutton.FloatingActionButton
        android:id="@+id/fabNewTab"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom|end"
        android:layout_margin="20dp"
        android:contentDescription="New tab"
        android:src="@android:drawable/ic_input_add"
        app:backgroundTint="@color/onni_accent_cyan"
        app:tint="@color/onni_bg_dark" />
</FrameLayout>
""",

    "app/src/main/java/com/onni/browser/SplashActivity.kt": """/**
 * File: app/src/main/java/com/onni/browser/SplashActivity.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Animated cold-start splash screen performing a smooth zoom-in and
 *          fade-in reveal of @drawable/ic_onni_logo before launching MainActivity.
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

        binding.splashBrandContainer.animate()
            .alpha(1f)
            .scaleX(1f)
            .scaleY(1f)
            .setDuration(750L)
            .setInterpolator(DecelerateInterpolator(2f))
            .start()

        handler.postDelayed({
            val launchIntent = Intent(this, MainActivity::class.java).apply {
                data = intent?.data
            }
            startActivity(launchIntent)
            overridePendingTransition(android.R.anim.fade_in, android.R.anim.fade_out)
            finish()
        }, 1250L)
    }

    override fun onDestroy() {
        handler.removeCallbacksAndMessages(null)
        super.onDestroy()
    }
}
""",

    "app/src/main/java/com/onni/browser/TabModels.kt": """/**
 * File: app/src/main/java/com/onni/browser/TabModels.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Immutable/lightweight data classes representing browser tabs
 *          (Normal & Private), dual history entries (sites vs. videos),
 *          bookmarks, downloads, and persisted user settings.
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
    val desktopModeDefault: Boolean = false,
    val darkThemeEnabled: Boolean = true
)
""",

    "app/src/main/java/com/onni/browser/BrowserStorage.kt": """/**
 * File: app/src/main/java/com/onni/browser/BrowserStorage.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Lightweight SharedPreferences + JSON persistence layer for Onni's
 *          Normal tabs, Bookmarks, Dual History ("History" & "Video history"),
 *          Downloads log, and Settings. No external DB dependency required.
 */
package com.onni.browser

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject

class BrowserStorage(context: Context) {

    private val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)

    // --- Settings ---

    fun getSettings(): BrowserSettings = BrowserSettings(
        adBlockerEnabled = prefs.getBoolean(KEY_AD_BLOCK, true),
        desktopModeDefault = prefs.getBoolean(KEY_DESKTOP_DEFAULT, false),
        darkThemeEnabled = prefs.getBoolean(KEY_DARK_THEME, true)
    )

    fun saveSettings(settings: BrowserSettings) {
        prefs.edit()
            .putBoolean(KEY_AD_BLOCK, settings.adBlockerEnabled)
            .putBoolean(KEY_DESKTOP_DEFAULT, settings.desktopModeDefault)
            .putBoolean(KEY_DARK_THEME, settings.darkThemeEnabled)
            .apply()
    }

    // --- Dual History (General Sites + Video History) ---

    fun getHistory(videosOnly: Boolean): List<HistoryEntry> {
        val key = if (videosOnly) KEY_VIDEO_HISTORY else KEY_SITE_HISTORY
        val raw = prefs.getString(key, "[]") ?: "[]"
        return parseHistoryArray(raw)
    }

    fun addHistory(entry: HistoryEntry) {
        val key = if (entry.isVideo) KEY_VIDEO_HISTORY else KEY_SITE_HISTORY
        val list = getHistory(entry.isVideo).toMutableList()
        list.removeAll { it.url == entry.url }
        list.add(0, entry)
        if (list.size > MAX_HISTORY_ITEMS) list.subList(MAX_HISTORY_ITEMS, list.size).clear()
        saveHistoryArray(key, list)
    }

    fun clearHistory(videosOnly: Boolean? = null) {
        val editor = prefs.edit()
        if (videosOnly == null || !videosOnly) editor.putString(KEY_SITE_HISTORY, "[]")
        if (videosOnly == null || videosOnly) editor.putString(KEY_VIDEO_HISTORY, "[]")
        editor.apply()
    }

    private fun parseHistoryArray(raw: String): List<HistoryEntry> {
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

    private fun saveHistoryArray(key: String, list: List<HistoryEntry>) {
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

    // --- Bookmarks ---

    fun getBookmarks(): List<BookmarkEntry> {
        val raw = prefs.getString(KEY_BOOKMARKS, "[]") ?: "[]"
        val arr = JSONArray(raw)
        val result = mutableListOf<BookmarkEntry>()
        for (i in 0 until arr.length()) {
            val obj = arr.getJSONObject(i)
            result.add(
                BookmarkEntry(
                    id = obj.optString("id"),
                    title = obj.optString("title"),
                    url = obj.optString("url"),
                    createdAt = obj.optLong("createdAt")
                )
            )
        }
        return result
    }

    fun addBookmark(entry: BookmarkEntry) {
        val list = getBookmarks().toMutableList()
        list.removeAll { it.url == entry.url }
        list.add(0, entry)
        saveBookmarks(list)
    }

    fun removeBookmark(url: String) {
        val list = getBookmarks().filterNot { it.url == url }
        saveBookmarks(list)
    }

    private fun saveBookmarks(list: List<BookmarkEntry>) {
        val arr = JSONArray()
        list.forEach {
            arr.put(JSONObject().apply {
                put("id", it.id)
                put("title", it.title)
                put("url", it.url)
                put("createdAt", it.createdAt)
            })
        }
        prefs.edit().putString(KEY_BOOKMARKS, arr.toString()).apply()
    }

    // --- Downloads Log ---

    fun getDownloads(): List<DownloadEntry> {
        val raw = prefs.getString(KEY_DOWNLOADS, "[]") ?: "[]"
        val arr = JSONArray(raw)
        val result = mutableListOf<DownloadEntry>()
        for (i in 0 until arr.length()) {
            val obj = arr.getJSONObject(i)
            result.add(
                DownloadEntry(
                    id = obj.optString("id"),
                    fileName = obj.optString("fileName"),
                    url = obj.optString("url"),
                    timestamp = obj.optLong("timestamp")
                )
            )
        }
        return result
    }

    fun addDownload(entry: DownloadEntry) {
        val list = getDownloads().toMutableList()
        list.add(0, entry)
        val arr = JSONArray()
        list.forEach {
            arr.put(JSONObject().apply {
                put("id", it.id)
                put("fileName", it.fileName)
                put("url", it.url)
                put("timestamp", it.timestamp)
            })
        }
        prefs.edit().putString(KEY_DOWNLOADS, arr.toString()).apply()
    }

    companion object {
        private const val PREFS_NAME = "onni_browser_prefs"
        private const val KEY_AD_BLOCK = "ad_block_enabled"
        private const val KEY_DESKTOP_DEFAULT = "desktop_mode_default"
        private const val KEY_DARK_THEME = "dark_theme_enabled"
        private const val KEY_SITE_HISTORY = "site_history_json"
        private const val KEY_VIDEO_HISTORY = "video_history_json"
        private const val KEY_BOOKMARKS = "bookmarks_json"
        private const val KEY_DOWNLOADS = "downloads_json"
        private const val MAX_HISTORY_ITEMS = 250
    }
}
""",

    "app/src/main/java/com/onni/browser/MainActivity.kt": """/**
 * File: app/src/main/java/com/onni/browser/MainActivity.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Core browser host managing the Aloha-style horizontal ViewPager2
 *          tab switcher, edge-swipe auto-new-tab creation, looping muted
 *          bg_anime_loop VideoView Start Page, built-in ad-blocker, dual history
 *          tracking, WebView long-press 11-option glass bottom sheet, and all
 *          overlay dialogs.
 */
package com.onni.browser

import android.annotation.SuppressLint
import android.app.DownloadManager
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.os.Environment
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.view.inputmethod.EditorInfo
import android.webkit.URLUtil
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Toast
import androidx.activity.OnBackPressedCallback
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import androidx.recyclerview.widget.RecyclerView
import androidx.viewpager2.widget.ViewPager2
import com.onni.browser.databinding.ActivityMainBinding
import com.onni.browser.databinding.ItemBrowserTabBinding
import java.io.ByteArrayInputStream
import java.net.URLEncoder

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
    private var lastPagerState = ViewPager2.SCROLL_STATE_IDLE
    private var isEdgeCreatingTab = false

    private val adDomains = setOf(
        "doubleclick.net", "googlesyndication.com", "googleadservices.com",
        "adservice.google.com", "ads.youtube.com", "adnxs.com", "taboola.com",
        "outbrain.com", "popads.net", "propellerads.com", "pagead2.googlesyndication.com"
    )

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
        setupBackNavigation()

        intent?.data?.toString()?.let { externalUrl ->
            if (externalUrl.startsWith("http")) {
                loadUrlInCurrentTab(externalUrl)
            }
        }
        updateChromeUI()
    }

    private fun setupViewPager() {
        tabAdapter = TabPagerAdapter()
        binding.tabViewPager.adapter = tabAdapter
        binding.tabViewPager.offscreenPageLimit = 2

        // Aloha-style horizontal scale-down & dark gap PageTransformer
        binding.tabViewPager.setPageTransformer { page, position ->
            val absPos = kotlin.math.abs(position)
            page.scaleY = 1f - (0.06f * absPos.coerceAtMost(1f))
            page.scaleX = 1f - (0.06f * absPos.coerceAtMost(1f))
            page.translationX = -position * 18f
            page.alpha = 1f - (0.25f * absPos.coerceAtMost(1f))
        }

        binding.tabViewPager.registerOnPageChangeCallback(object : ViewPager2.OnPageChangeCallback() {
            override fun onPageSelected(position: Int) {
                updateChromeUI()
            }

            override fun onPageScrollStateChanged(state: Int) {
                // Auto-create new Start Page tab when overscrolling past first or last tab
                if (lastPagerState == ViewPager2.SCROLL_STATE_DRAGGING &&
                    state == ViewPager2.SCROLL_STATE_SETTLING && !isEdgeCreatingTab
                ) {
                    val current = binding.tabViewPager.currentItem
                    if (current == activeTabs.lastIndex && !binding.tabViewPager.canScrollHorizontally(1)) {
                        isEdgeCreatingTab = true
                        createNewTab(isPrivate = isPrivateMode, switchTo = true)
                        binding.tabViewPager.postDelayed({ isEdgeCreatingTab = false }, 350L)
                    } else if (current == 0 && !binding.tabViewPager.canScrollHorizontally(-1)) {
                        isEdgeCreatingTab = true
                        createNewTab(isPrivate = isPrivateMode, switchTo = true, insertAtStart = true)
                        binding.tabViewPager.postDelayed({ isEdgeCreatingTab = false }, 350L)
                    }
                }
                lastPagerState = state
            }
        })
    }

    private fun setupTopBar() {
        binding.etTopUrl.setOnEditorActionListener { v, actionId, _ ->
            if (actionId == EditorInfo.IME_ACTION_GO || actionId == EditorInfo.IME_ACTION_SEARCH) {
                val input = v.text.toString().trim()
                if (input.isNotEmpty()) loadUrlInCurrentTab(resolveUrl(input))
                true
            } else false
        }

        binding.btnReload.setOnClickListener {
            currentWebView()?.reload()
        }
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

        binding.btnHome.setOnClickListener {
            showStartPageInCurrentTab()
        }

        binding.btnMenu.setOnClickListener {
            binding.menuPinkDot.visibility = View.GONE
            DialogsAndScreens.showGlassMenuSheet(this)
        }

        binding.btnDownloads.setOnClickListener {
            DialogsAndScreens.showDownloadsDialog(this)
        }

        binding.btnTabs.setOnClickListener {
            DialogsAndScreens.showTabGridDialog(this)
        }
    }

    private fun setupBackNavigation() {
        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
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
        })
    }

    fun currentTab(): BrowserTab? = activeTabs.getOrNull(binding.tabViewPager.currentItem)

    fun currentTabIndex(): Int = binding.tabViewPager.currentItem

    private fun currentWebView(): WebView? = currentTab()?.id?.let { webViewCache[it] }

    fun resolveUrl(input: String): String {
        return when {
            input.startsWith("http://") || input.startsWith("https://") -> input
            input.contains(".") && !input.contains(" ") -> "https://$input"
            else -> "https://www.google.com/search?q=${URLEncoder.encode(input, "UTF-8")}"
        }
    }

    fun loadUrlInCurrentTab(url: String) {
        val tab = currentTab() ?: return
        tab.url = url
        tab.isStartPage = false
        tab.lastUpdated = System.currentTimeMillis()
        tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
        updateChromeUI()
    }

    private fun showStartPageInCurrentTab() {
        val tab = currentTab() ?: return
        tab.isStartPage = true
        tab.title = "Start Page"
        tab.url = ""
        tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
        updateChromeUI()
    }

    fun createNewTab(
        url: String? = null,
        isPrivate: Boolean = false,
        switchTo: Boolean = true,
        insertAtStart: Boolean = false
    ) {
        if (isPrivate && !isPrivateMode && switchTo) {
            isPrivateMode = true
        } else if (!isPrivate && isPrivateMode && switchTo) {
            isPrivateMode = false
        }

        val targetList = if (isPrivate) privateTabs else normalTabs
        val newTab = BrowserTab(
            url = url ?: "",
            title = if (url.isNullOrBlank()) "Start Page" else url,
            isPrivate = isPrivate,
            isDesktopMode = storage.getSettings().desktopModeDefault,
            isStartPage = url.isNullOrBlank()
        )
        if (insertAtStart) targetList.add(0, newTab) else targetList.add(newTab)
        tabAdapter.notifyDataSetChanged()

        if (switchTo) {
            val targetIdx = if (insertAtStart) 0 else targetList.lastIndex
            binding.tabViewPager.setCurrentItem(targetIdx, true)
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
            binding.tabViewPager.setCurrentItem(index, false)
        }
        updateChromeUI()
    }

    fun closeTab(index: Int, privateList: Boolean) {
        val list = if (privateList) privateTabs else normalTabs
        if (index !in list.indices) return
        val removed = list.removeAt(index)
        webViewCache.remove(removed.id)?.destroy()
        if (list.isEmpty()) list.add(BrowserTab(isPrivate = privateList))
        tabAdapter.notifyDataSetChanged()
        updateChromeUI()
    }

    fun closeAllTabs(privateList: Boolean) {
        val list = if (privateList) privateTabs else normalTabs
        list.forEach { webViewCache.remove(it.id)?.destroy() }
        list.clear()
        list.add(BrowserTab(isPrivate = privateList))
        tabAdapter.notifyDataSetChanged()
        updateChromeUI()
    }

    fun toggleDesktopModeCurrentTab() {
        val tab = currentTab() ?: return
        tab.isDesktopMode = !tab.isDesktopMode
        currentWebView()?.let { wv ->
            wv.settings.userAgentString = if (tab.isDesktopMode) DESKTOP_UA else null
            wv.settings.useWideViewPort = tab.isDesktopMode
            wv.settings.loadWithOverviewMode = tab.isDesktopMode
            wv.reload()
        }
        Toast.makeText(
            this,
            if (tab.isDesktopMode) "Desktop site enabled" else "Mobile site enabled",
            Toast.LENGTH_SHORT
        ).show()
    }

    fun updateChromeUI() {
        val tab = currentTab()
        val isStart = tab?.isStartPage ?: true
        binding.topUrlBar.visibility = if (isStart) View.GONE else View.VISIBLE
        if (!isStart && tab != null) {
            binding.etTopUrl.setText(tab.url)
        }
        binding.tvTabCount.text = activeTabs.size.toString()
        binding.tvTabCount.setBackgroundResource(
            if (isPrivateMode) R.drawable.bg_tab_active_border else R.drawable.bg_tab_inactive_border
        )
    }

    fun downloadUrl(url: String, fileNameHint: String? = null) {
        try {
            val fileName = fileNameHint ?: URLUtil.guessFileName(url, null, null)
            val request = DownloadManager.Request(Uri.parse(url))
                .setTitle(fileName)
                .setDescription("Downloading with Onni")
                .setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED)
                .setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, fileName)
            val dm = getSystemService(Context.DOWNLOAD_SERVICE) as DownloadManager
            dm.enqueue(request)
            storage.addDownload(DownloadEntry(fileName = fileName, url = url))
            Toast.makeText(this, "Downloading $fileName", Toast.LENGTH_SHORT).show()
        } catch (e: Exception) {
            Toast.makeText(this, "Download failed: ${e.localizedMessage}", Toast.LENGTH_SHORT).show()
        }
    }

    fun copyToClipboard(label: String, text: String) {
        val cb = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
        cb.setPrimaryClip(ClipData.newPlainText(label, text))
        Toast.makeText(this, "Copied to clipboard", Toast.LENGTH_SHORT).show()
    }

    fun shareText(text: String) {
        val sendIntent = Intent(Intent.ACTION_SEND).apply {
            putExtra(Intent.EXTRA_TEXT, text)
            type = "text/plain"
        }
        startActivity(Intent.createChooser(sendIntent, "Share via"))
    }

    // --- ViewPager2 Tab Adapter ---

    inner class TabPagerAdapter : RecyclerView.Adapter<TabPagerAdapter.TabViewHolder>() {

        inner class TabViewHolder(val itemBinding: ItemBrowserTabBinding) :
            RecyclerView.ViewHolder(itemBinding.root)

        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): TabViewHolder {
            val itemBinding = ItemBrowserTabBinding.inflate(
                LayoutInflater.from(parent.context), parent, false
            )
            return TabViewHolder(itemBinding)
        }

        override fun getItemCount(): Int = activeTabs.size

        @SuppressLint("SetJavaScriptEnabled")
        override fun onBindViewHolder(holder: TabViewHolder, position: Int) {
            val tab = activeTabs[position]
            val b = holder.itemBinding

            if (tab.isStartPage) {
                b.startPageContainer.visibility = View.VISIBLE
                b.swipeRefreshLayout.visibility = View.GONE
                b.tvStartBadge.text = if (tab.isPrivate) "ONNI PRIVATE" else "ONNI"
                b.tvStartBadge.setTextColor(
                    ContextCompat.getColor(
                        this@MainActivity,
                        if (tab.isPrivate) R.color.onni_private_accent else R.color.onni_text_primary
                    )
                )

                val videoUri = Uri.parse("android.resource://$packageName/${R.raw.bg_anime_loop}")
                b.bgVideoView.setVideoURI(videoUri)
                b.bgVideoView.setOnPreparedListener { mp ->
                    mp.isLooping = true
                    mp.setVolume(0f, 0f)
                    b.bgVideoView.start()
                }

                b.etStartSearch.setText("")
                b.etStartSearch.setOnEditorActionListener { v, actionId, _ ->
                    if (actionId == EditorInfo.IME_ACTION_SEARCH || actionId == EditorInfo.IME_ACTION_GO) {
                        val q = v.text.toString().trim()
                        if (q.isNotEmpty()) loadUrlInCurrentTab(resolveUrl(q))
                        true
                    } else false
                }
            } else {
                b.startPageContainer.visibility = View.GONE
                b.bgVideoView.stopPlayback()
                b.swipeRefreshLayout.visibility = View.VISIBLE

                // Custom Cyan Pull-to-Refresh Spinner
                b.swipeRefreshLayout.setColorSchemeColors(
                    ContextCompat.getColor(this@MainActivity, R.color.onni_accent_cyan)
                )
                b.swipeRefreshLayout.setProgressBackgroundColorSchemeColor(
                    ContextCompat.getColor(this@MainActivity, R.color.onni_surface_elevated)
                )

                val wv = b.webView
                webViewCache[tab.id] = wv

                wv.settings.apply {
                    javaScriptEnabled = true
                    domStorageEnabled = true
                    databaseEnabled = !tab.isPrivate
                    mediaPlaybackRequiresUserGesture = false
                    mixedContentMode = WebSettings.MIXED_CONTENT_COMPATIBILITY_MODE
                    userAgentString = if (tab.isDesktopMode) DESKTOP_UA else null
                    useWideViewPort = tab.isDesktopMode
                    loadWithOverviewMode = tab.isDesktopMode
                }

                wv.webViewClient = object : WebViewClient() {
                    override fun shouldInterceptRequest(
                        view: WebView?,
                        request: WebResourceRequest?
                    ): WebResourceResponse? {
                        if (storage.getSettings().adBlockerEnabled) {
                            val host = request?.url?.host?.lowercase() ?: ""
                            if (adDomains.any { host.endsWith(it) }) {
                                return WebResourceResponse("text/plain", "utf-8", ByteArrayInputStream(ByteArray(0)))
                            }
                        }
                        return super.shouldInterceptRequest(view, request)
                    }

                    override fun onPageFinished(view: WebView?, url: String?) {
                        b.swipeRefreshLayout.isRefreshing = false
                        binding.pageProgressBar.visibility = View.GONE
                        val loadedUrl = url ?: return
                        tab.url = loadedUrl
                        tab.title = view?.title ?: loadedUrl
                        if (!tab.isPrivate && loadedUrl.startsWith("http")) {
                            val isVideoPage = loadedUrl.contains("youtube.com/watch") ||
                                    loadedUrl.contains("vimeo.com") ||
                                    loadedUrl.endsWith(".mp4")
                            storage.addHistory(
                                HistoryEntry(title = tab.title, url = loadedUrl, isVideo = isVideoPage)
                            )
                        }
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            updateChromeUI()
                        }
                    }
                }

                wv.webChromeClient = object : WebChromeClient() {
                    override fun onProgressChanged(view: WebView?, newProgress: Int) {
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            binding.pageProgressBar.visibility =
                                if (newProgress in 1..99) View.VISIBLE else View.GONE
                            binding.pageProgressBar.progress = newProgress
                        }
                    }
                }

                wv.setDownloadListener { url, _, contentDisposition, mimeType, _ ->
                    downloadUrl(url, URLUtil.guessFileName(url, contentDisposition, mimeType))
                }

                wv.setOnLongClickListener {
                    val result = wv.hitTestResult
                    val targetUrl = result.extra
                    if (!targetUrl.isNullOrBlank()) {
                        DialogsAndScreens.showLongPressContextSheet(
                            this@MainActivity,
                            targetUrl,
                            result.type == WebView.HitTestResult.IMAGE_TYPE ||
                                    result.type == WebView.HitTestResult.SRC_IMAGE_ANCHOR_TYPE
                        )
                        true
                    } else false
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
""",

    "app/src/main/java/com/onni/browser/DialogsAndScreens.kt": """/**
 * File: app/src/main/java/com/onni/browser/DialogsAndScreens.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Modular collection of Onni's glass overlays and management screens:
 *          1. WebView Long-Press 11-Option Glass Bottom Sheet
 *          2. Bottom Glass Menu Sheet (Clear, History, Bookmarks, Settings, Private, Desktop, Exit)
 *          3. 2-Column Tab Grid Screen with Normal/Private switcher & 3-dot popup
 *          4. Dual History Dialog ("History" vs. "Video history" + search)
 *          5. Bookmarks, Downloads, and Settings Dialogs
 */
package com.onni.browser

import android.app.Dialog
import android.graphics.Color
import android.graphics.drawable.ColorDrawable
import android.text.Editable
import android.text.TextWatcher
import android.view.Gravity
import android.view.LayoutInflater
import android.view.ViewGroup
import android.widget.ArrayAdapter
import android.widget.EditText
import android.widget.ImageButton
import android.widget.LinearLayout
import android.widget.ListView
import android.widget.PopupMenu
import android.widget.TextView
import android.widget.Toast
import androidx.core.content.ContextCompat
import androidx.recyclerview.widget.GridLayoutManager
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import com.google.android.material.bottomsheet.BottomSheetDialog
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import com.google.android.material.materialswitch.MaterialSwitch
import com.onni.browser.databinding.DialogGlassMenuBinding
import com.onni.browser.databinding.DialogTabGridBinding

object DialogsAndScreens {

    // 1. Long-Press 11-Option Glass Bottom Sheet
    fun showLongPressContextSheet(activity: MainActivity, targetUrl: String, isImage: Boolean) {
        val sheet = BottomSheetDialog(activity, R.style.Theme_Onni_GlassBottomSheet)
        val container = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundResource(R.drawable.bg_glass_card)
            setPadding(24, 24, 24, 24)
        }

        val urlHeader = TextView(activity).apply {
            text = targetUrl
            maxLines = 2
            textSize = 13f
            setTextColor(ContextCompat.getColor(activity, R.color.onni_accent_cyan))
            setPadding(16, 12, 16, 20)
        }
        container.addView(urlHeader)

        val options = listOf(
            "Open" to { activity.loadUrlInCurrentTab(targetUrl) },
            "Open in new tab" to { activity.createNewTab(targetUrl, isPrivate = false, switchTo = true) },
            "Open in background tab" to { activity.createNewTab(targetUrl, isPrivate = false, switchTo = false) },
            "Open in new private tab" to { activity.createNewTab(targetUrl, isPrivate = true, switchTo = true) },
            "Copy link" to { activity.copyToClipboard("Link", targetUrl) },
            "Copy link text" to { activity.copyToClipboard("Link text", targetUrl) },
            "Download image" to { activity.downloadUrl(targetUrl) },
            "Show image" to { activity.loadUrlInCurrentTab(targetUrl) },
            "Copy image" to { activity.copyToClipboard("Image URL", targetUrl) },
            "Share image" to { activity.shareText(targetUrl) },
            "Search image via Google Lens" to {
                activity.createNewTab(
                    "https://lens.google.com/uploadbyurl?url=${java.net.URLEncoder.encode(targetUrl, "UTF-8")}",
                    switchTo = true
                )
            }
        )

        val listView = ListView(activity).apply {
            divider = ColorDrawable(ContextCompat.getColor(activity, R.color.onni_glass_divider))
            dividerHeight = 1
            adapter = ArrayAdapter(
                activity,
                android.R.layout.simple_list_item_1,
                options.map { it.first }
            )
            setOnItemClickListener { _, _, position, _ ->
                options[position].second.invoke()
                sheet.dismiss()
            }
        }
        container.addView(listView)
        sheet.setContentView(container)
        sheet.show()
    }

    // 2. Bottom Glass Menu Sheet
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
            showSettingsDialog(activity)
        }
        b.rowNewPrivateTab.setOnClickListener {
            activity.createNewTab(isPrivate = true, switchTo = true)
            sheet.dismiss()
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

    // 3. 2-Column Tab Grid Screen
    fun showTabGridDialog(activity: MainActivity) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val b = DialogTabGridBinding.inflate(LayoutInflater.from(activity))
        dialog.setContentView(b.root)

        var showingPrivate = activity.isPrivateMode
        var isGrid = true

        fun activeList() = if (showingPrivate) activity.privateTabs else activity.normalTabs

        lateinit var gridAdapter: RecyclerView.Adapter<*>
        fun refreshModeButtons() {
            b.btnModeNormal.setTextColor(
                ContextCompat.getColor(
                    activity,
                    if (!showingPrivate) R.color.onni_accent_cyan else R.color.onni_text_secondary
                )
            )
            b.btnModePrivate.setTextColor(
                ContextCompat.getColor(
                    activity,
                    if (showingPrivate) R.color.onni_private_accent else R.color.onni_text_secondary
                )
            )
            gridAdapter.notifyDataSetChanged()
        }

        gridAdapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
            override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): RecyclerView.ViewHolder {
                val card = LinearLayout(parent.context).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(24, 24, 24, 24)
                    layoutParams = RecyclerView.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT, 300
                    ).apply { setMargins(12, 12, 12, 12) }
                }
                val title = TextView(parent.context).apply {
                    id = android.R.id.text1
                    textSize = 14f
                    maxLines = 2
                    setTextColor(ContextCompat.getColor(parent.context, R.color.onni_text_primary))
                }
                val closeBtn = ImageButton(parent.context).apply {
                    id = android.R.id.button1
                    setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
                    setBackgroundColor(Color.TRANSPARENT)
                    setColorFilter(ContextCompat.getColor(parent.context, R.color.onni_text_secondary))
                }
                card.addView(title)
                card.addView(closeBtn)
                return object : RecyclerView.ViewHolder(card) {}
            }

            override fun getItemCount(): Int = activeList().size

            override fun onBindViewHolder(holder: RecyclerView.ViewHolder, position: Int) {
                val tab = activeList()[position]
                val isCurrent = (showingPrivate == activity.isPrivateMode) && (position == activity.currentTabIndex())
                holder.itemView.setBackgroundResource(
                    if (isCurrent) R.drawable.bg_tab_active_border else R.drawable.bg_tab_inactive_border
                )
                holder.itemView.findViewById<TextView>(android.R.id.text1).text =
                    tab.title.ifBlank { "Start Page" }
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
        b.rvTabGrid.adapter = gridAdapter

        b.btnModeNormal.setOnClickListener { showingPrivate = false; refreshModeButtons() }
        b.btnModePrivate.setOnClickListener { showingPrivate = true; refreshModeButtons() }

        b.fabNewTab.setOnClickListener {
            activity.createNewTab(isPrivate = showingPrivate, switchTo = true)
            dialog.dismiss()
        }

        b.btnTabMoreMenu.setOnClickListener { anchor ->
            val popup = PopupMenu(activity, anchor)
            popup.menu.add("Select")
            popup.menu.add(if (isGrid) "View as list" else "View as grid")
            popup.menu.add("Close all tabs")
            popup.setOnMenuItemClickListener { item ->
                when (item.title) {
                    "View as list", "View as grid" -> {
                        isGrid = !isGrid
                        b.rvTabGrid.layoutManager =
                            if (isGrid) GridLayoutManager(activity, 2) else LinearLayoutManager(activity)
                    }
                    "Close all tabs" -> {
                        activity.closeAllTabs(showingPrivate)
                        dialog.dismiss()
                    }
                    "Select" -> Toast.makeText(activity, "Tap a tab to switch or X to close", Toast.LENGTH_SHORT).show()
                }
                true
            }
            popup.show()
        }

        refreshModeButtons()
        dialog.show()
    }

    // 4. Dual History Dialog ("History" vs "Video history")
    fun showDualHistoryDialog(activity: MainActivity) {
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(ContextCompat.getColor(activity, R.color.onni_bg_dark))
            setPadding(32, 32, 32, 32)
        }

        var showingVideos = false
        val searchBox = EditText(activity).apply {
            hint = "Search history..."
            setBackgroundResource(R.drawable.bg_glass_pill)
            setTextColor(ContextCompat.getColor(activity, R.color.onni_text_primary))
            setHintTextColor(ContextCompat.getColor(activity, R.color.onni_text_secondary))
            setPadding(40, 24, 40, 24)
        }
        val listView = ListView(activity)
        val toggleBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(0, 24, 0, 0)
        }
        val btnSites = TextView(activity).apply {
            text = "History"
            setPadding(40, 20, 40, 20)
            setBackgroundResource(R.drawable.bg_glass_pill)
            setTextColor(ContextCompat.getColor(activity, R.color.onni_accent_cyan))
        }
        val btnVideos = TextView(activity).apply {
            text = "Video history"
            setPadding(40, 20, 40, 20)
            setBackgroundResource(R.drawable.bg_glass_pill)
            setTextColor(ContextCompat.getColor(activity, R.color.onni_text_secondary))
        }

        fun reload(query: String = "") {
            val items = activity.storage.getHistory(showingVideos)
                .filter { query.isBlank() || it.title.contains(query, true) || it.url.contains(query, true) }
            listView.adapter = ArrayAdapter(
                activity,
                android.R.layout.simple_list_item_1,
                items.map { "${it.title}\\n${it.url}" }
            )
            listView.setOnItemClickListener { _, _, pos, _ ->
                activity.loadUrlInCurrentTab(items[pos].url)
            }
        }

        btnSites.setOnClickListener {
            showingVideos = false
            btnSites.setTextColor(ContextCompat.getColor(activity, R.color.onni_accent_cyan))
            btnVideos.setTextColor(ContextCompat.getColor(activity, R.color.onni_text_secondary))
            reload(searchBox.text.toString())
        }
        btnVideos.setOnClickListener {
            showingVideos = true
            btnVideos.setTextColor(ContextCompat.getColor(activity, R.color.onni_accent_pink))
            btnSites.setTextColor(ContextCompat.getColor(activity, R.color.onni_text_secondary))
            reload(searchBox.text.toString())
        }
        searchBox.addTextChangedListener(object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                reload(s?.toString() ?: "")
            }
            override fun afterTextChanged(s: Editable?) {}
        })

        toggleBar.addView(btnSites)
        toggleBar.addView(btnVideos)
        root.addView(searchBox)
        root.addView(listView, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 900))
        root.addView(toggleBar)

        reload()
        MaterialAlertDialogBuilder(activity)
            .setView(root)
            .setNegativeButton("Close", null)
            .show()
    }

    // 5. Bookmarks, Downloads, and Settings Dialogs
    fun showBookmarksDialog(activity: MainActivity) {
        val list = activity.storage.getBookmarks()
        val labels = if (list.isEmpty()) arrayOf("No bookmarks yet") else list.map { "${it.title}\\n${it.url}" }.toTypedArray()
        MaterialAlertDialogBuilder(activity)
            .setTitle("Bookmarks")
            .setItems(labels) { _, which ->
                if (list.isNotEmpty()) activity.loadUrlInCurrentTab(list[which].url)
            }
            .setPositiveButton("Add current") { _, _ ->
                activity.currentTab()?.takeIf { !it.isStartPage }?.let {
                    activity.storage.addBookmark(BookmarkEntry(title = it.title, url = it.url))
                    Toast.makeText(activity, "Bookmarked!", Toast.LENGTH_SHORT).show()
                }
            }
            .setNegativeButton("Close", null)
            .show()
    }

    fun showDownloadsDialog(activity: MainActivity) {
        val list = activity.storage.getDownloads()
        val labels = if (list.isEmpty()) arrayOf("No downloads yet") else list.map { it.fileName }.toTypedArray()
        MaterialAlertDialogBuilder(activity)
            .setTitle("Downloads")
            .setItems(labels, null)
            .setNegativeButton("Close", null)
            .show()
    }

    fun showSettingsDialog(activity: MainActivity) {
        val current = activity.storage.getSettings()
        val container = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(48, 32, 48, 16)
        }
        val adSwitch = MaterialSwitch(activity).apply {
            text = "Built-in Ad-Blocker"
            isChecked = current.adBlockerEnabled
        }
        val desktopSwitch = MaterialSwitch(activity).apply {
            text = "Default to Desktop Mode"
            isChecked = current.desktopModeDefault
        }
        val darkSwitch = MaterialSwitch(activity).apply {
            text = "Dark Theme (#12151E)"
            isChecked = current.darkThemeEnabled
        }
        container.addView(adSwitch)
        container.addView(desktopSwitch)
        container.addView(darkSwitch)

        MaterialAlertDialogBuilder(activity)
            .setTitle("Onni Settings")
            .setView(container)
            .setPositiveButton("Save") { _, _ ->
                activity.storage.saveSettings(
                    BrowserSettings(
                        adBlockerEnabled = adSwitch.isChecked,
                        desktopModeDefault = desktopSwitch.isChecked,
                        darkThemeEnabled = darkSwitch.isChecked
                    )
                )
                Toast.makeText(activity, "Settings saved", Toast.LENGTH_SHORT).show()
            }
            .setNegativeButton("Cancel", null)
            .show()
    }
}
""",
}


def main() -> None:
    root = Path.cwd()
    for rel_path, content in FILES.items():
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print(f"Created: {rel_path}")

    # Create empty asset directories for binary media
    (root / "app/src/main/res/raw").mkdir(parents=True, exist_ok=True)
    (root / "app/src/main/res/drawable").mkdir(parents=True, exist_ok=True)

    print(f"\nDone! Generated {len(FILES)} files.")
    print("Next steps:")
    print("  1. Place your logo at: app/src/main/res/drawable/ic_onni_logo.png")
    print("  2. Place your video at: app/src/main/res/raw/bg_anime_loop.mp4")
    print("  3. Run 'gradle wrapper' (or open in Android Studio) to generate gradlew")


if __name__ == "__main__":
    main()
