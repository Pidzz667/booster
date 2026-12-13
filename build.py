python
import os, pathlib

def write_file(path, content):
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.lstrip("\n"), encoding="utf-8")

write_file("settings.gradle", """
pluginManagement {
    repositories {
        google()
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
rootProject.name = "PidzX"
include ":app"
""")

write_file("build.gradle", """
plugins {
    id "com.android.application" version "8.2.2" apply false
    id "org.jetbrains.kotlin.android" version "1.9.22" apply false
}
""")

write_file("gradle.properties", """
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
""")

write_file("app/build.gradle", """
plugins {
    id "com.android.application"
    id "org.jetbrains.kotlin.android"
}

android {
    namespace "com.pidzx.booster"
    compileSdk 34

    defaultConfig {
        applicationId "com.pidzx.booster"
        minSdk 24
        targetSdk 34
        versionCode 3
        versionName "3.0-ShizukuPixel"
    }

    buildTypes {
        release {
            minifyEnabled false
        }
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation "androidx.core:core-ktx:1.12.0"
    implementation "androidx.appcompat:appcompat:1.6.1"
    implementation "com.google.android.material:material:1.11.0"
    implementation "androidx.constraintlayout:constraintlayout:2.1.4"
    implementation "dev.rikka.shizuku:api:13.1.5"
    implementation "dev.rikka.shizuku:provider:13.1.5"
}
""")

write_file("app/src/main/AndroidManifest.xml", """
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <uses-permission android:name="android.permission.KILL_BACKGROUND_PROCESSES" />
    <uses-permission android:name="moe.shizuku.manager.permission.API_V23" />

    <queries>
        <package android:name="com.dts.freefireth" />
        <package android:name="com.dts.freefiremax" />
        <package android:name="moe.shizuku.privileged.api" />
    </queries>

    <application
        android:allowBackup="true"
        android:icon="@drawable/ic_pidzx_logo"
        android:label="PidzX"
        android:supportsRtl="true"
        android:theme="@style/Theme.PidzX">

        <provider
            android:name="rikka.shizuku.ShizukuProvider"
            android:authorities="${applicationId}.shizuku"
            android:multiprocess="false"
            android:enabled="true"
            android:exported="true"
            android:permission="android.permission.INTERACT_ACROSS_USERS_FULL" />

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:screenOrientation="portrait">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
""")

write_file("app/src/main/res/drawable/ic_pidzx_logo.xml", """
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#0B0E17"
        android:pathData="M0,0h108v108h-108z" />
    <path
        android:fillColor="#00F5D4"
        android:pathData="M54,14 L90,34 L90,74 L54,94 L18,74 L18,34 Z"
        android:strokeWidth="3"
        android:strokeColor="#7B2CBF" />
    <path
        android:fillColor="#0B0E17"
        android:pathData="M54,24 L80,39 L80,69 L54,84 L28,69 L28,39 Z" />
    <path
        android:fillColor="#FF2A85"
        android:pathData="M42,36 L68,54 L42,72 Z" />
</vector>
""")

write_file("app/src/main/res/drawable/bg_cyber_card.xml", """
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <solid android:color="#141928" />
    <corners android:radius="18dp" />
    <stroke android:width="1.2dp" android:color="#26314D" />
</shape>
""")

write_file("app/src/main/res/drawable/bg_cyber_card_active.xml", """
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <gradient
        android:startColor="#162436"
        android:endColor="#1D1633"
        android:angle="135" />
    <corners android:radius="18dp" />
    <stroke android:width="1.5dp" android:color="#00F5D4" />
</shape>
""")

write_file("app/src/main/res/drawable/bg_neon_button.xml", """
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <gradient
        android:startColor="#00F5D4"
        android:endColor="#00BBF9"
        android:angle="0" />
    <corners android:radius="14dp" />
</shape>
""")

write_file("app/src/main/res/drawable/bg_ffmax_button.xml", """
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <gradient
        android:startColor="#FF2A85"
        android:endColor="#9B5DE5"
        android:angle="0" />
    <corners android:radius="14dp" />
</shape>
""")

write_file("app/src/main/res/drawable/bg_boost_ring.xml", """
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="oval">
    <solid android:color="#101624" />
    <stroke android:width="4dp" android:color="#00F5D4" />
</shape>
""")

write_file("app/src/main/res/values/themes.xml", """
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.PidzX" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <item name="colorPrimary">#00F5D4</item>
        <item name="colorPrimaryVariant">#00BBF9</item>
        <item name="colorOnPrimary">#0B0E17</item>
        <item name="colorSecondary">#FF2A85</item>
        <item name="android:statusBarColor">#090C14</item>
        <item name="android:navigationBarColor">#090C14</item>
        <item name="android:windowBackground">#090C14</item>
    </style>
</resources>
""")

write_file("app/src/main/res/layout/activity_main.xml", """
<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#090C14">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingHorizontal="20dp"
            android:paddingTop="16dp"
            android:paddingBottom="10dp">

            <ImageView
                android:layout_width="38dp"
                android:layout_height="38dp"
                android:src="@drawable/ic_pidzx_logo" />

            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginStart="12dp"
                android:layout_weight="1"
                android:orientation="vertical">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:letterSpacing="0.08"
                    android:text="PIDZX SHIZUKU"
                    android:textColor="#FFFFFF"
                    android:textSize="20sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tvShizukuStatus"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="SHIZUKU: MENUNGGU IZIN..."
                    android:textColor="#FFB703"
                    android:textSize="11sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <Button
                android:id="@+id/btnRequestShizuku"
                android:layout_width="wrap_content"
                android:layout_height="34dp"
                android:background="@drawable/bg_cyber_card_active"
                android:paddingHorizontal="12dp"
                android:text="IZIN SHIZUKU"
                android:textColor="#00F5D4"
                android:textSize="11sp"
                android:textStyle="bold"
                app:backgroundTint="@null" />
        </LinearLayout>

        <ScrollView
            android:id="@+id/pageBooster"
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_weight="1"
            android:scrollbars="none">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="18dp">

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:background="@drawable/bg_cyber_card"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="22dp">

                    <FrameLayout
                        android:layout_width="165dp"
                        android:layout_height="165dp">

                        <View
                            android:id="@+id/viewPulseRing"
                            android:layout_width="match_parent"
                            android:layout_height="match_parent"
                            android:background="@drawable/bg_boost_ring" />

                        <LinearLayout
                            android:id="@+id/btnCoreBoost"
                            android:layout_width="140dp"
                            android:layout_height="140dp"
                            android:layout_gravity="center"
                            android:background="@drawable/bg_cyber_card_active"
                            android:clickable="true"
                            android:focusable="true"
                            android:gravity="center"
                            android:orientation="vertical">

                            <TextView
                                android:id="@+id/tvRamPercent"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="64%"
                                android:textColor="#00F5D4"
                                android:textSize="30sp"
                                android:textStyle="bold" />

                            <TextView
                                android:id="@+id/tvBoostState"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="TAP BOOST"
                                android:textColor="#FFFFFF"
                                android:textSize="12sp"
                                android:textStyle="bold" />
                        </LinearLayout>
                    </FrameLayout>

                    <TextView
                        android:id="@+id/tvDeviceSpecSummary"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="14dp"
                        android:text="Device: Detecting Hardware..."
                        android:textColor="#A0AEC0"
                        android:textSize="12sp" />

                    <TextView
                        android:id="@+id/tvActiveModulesCount"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="0/6 Modul Aktif • Target Grafik: PIXEL"
                        android:textColor="#00F5D4"
                        android:textSize="12sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="20dp"
                    android:layout_marginBottom="10dp"
                    android:letterSpacing="0.06"
                    android:text="GAME LAUNCHER (AUTO BOOSTER)"
                    android:textColor="#E2E8F0"
                    android:textSize="13sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:background="@drawable/bg_cyber_card"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Free Fire (Original)"
                            android:textColor="#FFFFFF"
                            android:textSize="16sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/tvStatusFF"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="2dp"
                            android:text="com.dts.freefireth"
                            android:textColor="#94A3B8"
                            android:textSize="11sp" />
                    </LinearLayout>

                    <Button
                        android:id="@+id/btnLaunchFF"
                        android:layout_width="wrap_content"
                        android:layout_height="42dp"
                        android:background="@drawable/bg_neon_button"
                        android:paddingHorizontal="18dp"
                        android:text="LAUNCH FF"
                        android:textColor="#090C14"
                        android:textSize="12sp"
                        android:textStyle="bold"
                        app:backgroundTint="@null" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/bg_cyber_card"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Free Fire MAX"
                            android:textColor="#FFFFFF"
                            android:textSize="16sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/tvStatusFFMax"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="2dp"
                            android:text="com.dts.freefiremax"
                            android:textColor="#94A3B8"
                            android:textSize="11sp" />
                    </LinearLayout>

                    <Button
                        android:id="@+id/btnLaunchFFMax"
                        android:layout_width="wrap_content"
                        android:layout_height="42dp"
                        android:background="@drawable/bg_ffmax_button"
                        android:paddingHorizontal="18dp"
                        android:text="LAUNCH MAX"
                        android:textColor="#FFFFFF"
                        android:textSize="12sp"
                        android:textStyle="bold"
                        app:backgroundTint="@null" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="16dp"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="14dp">

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="PIDZX SHIZUKU REALTIME LOG"
                        android:textColor="#00F5D4"
                        android:textSize="11sp"
                        android:textStyle="bold" />

                    <TextView
                        android:id="@+id/tvEngineLog"
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="6dp"
                        android:fontFamily="monospace"
                        android:text="> Pastikan Shizuku sudah aktif, lalu klik IZIN SHIZUKU di pojok kanan atas."
                        android:textColor="#CBD5E1"
                        android:textSize="11sp" />
                </LinearLayout>

            </LinearLayout>
        </ScrollView>

        <ScrollView
            android:id="@+id/pageTools"
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_weight="1"
            android:scrollbars="none"
            android:visibility="gone">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="18dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="SHIZUKU OPTIMIZATION TOOLS"
                    android:textColor="#00F5D4"
                    android:textSize="13sp"
                    android:textStyle="bold" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginBottom="14dp"
                    android:text="Setiap fitur langsung mengeksekusi perintah sistem melalui Shizuku untuk meringankan grafik dan melicinkan drag layar."
                    android:textColor="#94A3B8"
                    android:textSize="12sp" />

                <LinearLayout
                    android:id="@+id/cardPixelMode"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center_vertical"
                        android:orientation="horizontal">

                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="wrap_content"
                            android:layout_weight="1"
                            android:text="Grafik Burik / Target: Pixel (Shizuku)"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <com.google.android.material.switchmaterial.SwitchMaterial
                            android:id="@+id/swPixelMode"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="Fungsi: Menurunkan resolusi render Free Fire menjadi burik/pixel ringan (0.65x Downscale &amp; 540p Window Scale) via Shizuku agar GPU bekerja ekstra ringan, FPS stabil 60+, dan tarik drag lebih enteng."
                        android:textColor="#A0AEC0"
                        android:textSize="12sp" />

                    <Button
                        android:id="@+id/btnResetResolution"
                        android:layout_width="match_parent"
                        android:layout_height="38dp"
                        android:layout_marginTop="10dp"
                        android:background="@drawable/bg_cyber_card_active"
                        android:text="KEMBALIKAN RESOLUSI NORMAL (RESET)"
                        android:textColor="#FF2A85"
                        android:textSize="11sp"
                        android:textStyle="bold"
                        app:backgroundTint="@null" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/cardDrag80"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center_vertical"
                        android:orientation="horizontal">

                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="wrap_content"
                            android:layout_weight="1"
                            android:text="Drag 80% (Touch &amp; Glide Boost)"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <com.google.android.material.switchmaterial.SwitchMaterial
                            android:id="@+id/swDrag80"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="Fungsi: Mengatur pointer_speed ke level maksimal (+7) dan mempercepat respons sentuhan layar melalui Shizuku agar geseran drag tombol tembak ke atas lebih licin."
                        android:textColor="#A0AEC0"
                        android:textSize="12sp" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/cardSmoothScreen"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center_vertical"
                        android:orientation="horizontal">

                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="wrap_content"
                            android:layout_weight="1"
                            android:text="Smooth Screen (Max Hz &amp; Zero Delay)"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <com.google.android.material.switchmaterial.SwitchMaterial
                            android:id="@+id/swSmoothScreen"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="Fungsi: Mengunci refresh rate layar tertinggi dan memangkas skala animasi sistem agar geseran layar terasa mulus tanpa jeda."
                        android:textColor="#A0AEC0"
                        android:textSize="12sp" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/cardSmoothFps"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center_vertical"
                        android:orientation="horizontal">

                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="wrap_content"
                            android:layout_weight="1"
                            android:text="Smooth FPS (HWUI &amp; Game Mode)"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <com.google.android.material.switchmaterial.SwitchMaterial
                            android:id="@+id/swSmoothFps"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="Fungsi: Mengaktifkan profil performa tinggi (cmd game mode performance) untuk Free Fire &amp; Free Fire MAX agar frame rate tidak drop saat pertempuran jarak dekat."
                        android:textColor="#A0AEC0"
                        android:textSize="12sp" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/cardClean"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center_vertical"
                        android:orientation="horizontal">

                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="wrap_content"
                            android:layout_weight="1"
                            android:text="Clean (Shizuku Deep RAM &amp; Cache Trim)"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <com.google.android.material.switchmaterial.SwitchMaterial
                            android:id="@+id/swClean"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="Fungsi: Membersihkan cache aplikasi dan menghentikan proses latar belakang berat via Shizuku sebelum membuka game."
                        android:textColor="#A0AEC0"
                        android:textSize="12sp" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/cardNetStabilizer"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center_vertical"
                        android:orientation="horizontal">

                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="wrap_content"
                            android:layout_weight="1"
                            android:text="Low Latency WiFi &amp; Packet Priority"
                            android:textColor="#FFFFFF"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <com.google.android.material.switchmaterial.SwitchMaterial
                            android:id="@+id/swNetStabilizer"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="Fungsi: Menonaktifkan penghemat daya WiFi agar sinyal tetap responsif dan ping stabil."
                        android:textColor="#A0AEC0"
                        android:textSize="12sp" />
                </LinearLayout>

            </LinearLayout>
        </ScrollView>

        <ScrollView
            android:id="@+id/pageSensi"
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_weight="1"
            android:scrollbars="none"
            android:visibility="gone">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="18dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="AUTO HARDWARE SENSITIVITY"
                    android:textColor="#00F5D4"
                    android:textSize="13sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="10dp"
                    android:background="@drawable/bg_cyber_card_active"
                    android:orientation="vertical"
                    android:padding="16dp">

                    <TextView
                        android:id="@+id/tvDetectedPhoneName"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="HP Terdeteksi: Loading..."
                        android:textColor="#FFFFFF"
                        android:textSize="16sp"
                        android:textStyle="bold" />

                    <TextView
                        android:id="@+id/tvDetectedPhoneDetail"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="RAM: - | Resolusi: - | DPI Bawaan: -"
                        android:textColor="#00F5D4"
                        android:textSize="12sp" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="14dp"
                    android:background="@drawable/bg_cyber_card"
                    android:orientation="vertical"
                    android:padding="18dp">

                    <TextView
                        android:id="@+id/tvSensiFireButton"
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:text="Tombol Tembak: 48%"
                        android:textColor="#FF2A85"
                        android:textSize="18sp"
                        android:textStyle="bold" />

                    <TextView
                        android:id="@+id/tvSensiGeneral"
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="12dp"
                        android:text="Lihat Sekitar: 185"
                        android:textColor="#FFFFFF"
                        android:textSize="16sp"
                        android:textStyle="bold" />

                    <TextView
                        android:id="@+id/tvSensiDpi"
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="12dp"
                        android:text="DPI: 480"
                        android:textColor="#00F5D4"
                        android:textSize="17sp"
                        android:textStyle="bold" />

                    <View
                        android:layout_width="match_parent"
                        android:layout_height="1dp"
                        android:layout_marginVertical="14dp"
                        android:background="#26314D" />

                    <TextView
                        android:id="@+id/tvSensiScopes"
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:lineSpacingExtra="6dp"
                        android:text="Red Dot Sight: 178\n2x Scope: 172\n4x Scope: 165\nAWM Scope: 110\nLihat Sekeliling: 145"
                        android:textColor="#CBD5E1"
                        android:textSize="14sp" />

                    <Button
                        android:id="@+id/btnApplyDpiShizuku"
                        android:layout_width="match_parent"
                        android:layout_height="44dp"
                        android:layout_marginTop="16dp"
                        android:background="@drawable/bg_ffmax_button"
                        android:text="TERAPKAN DPI REKOMENDASI VIA SHIZUKU"
                        android:textColor="#FFFFFF"
                        android:textSize="12sp"
                        android:textStyle="bold"
                        app:backgroundTint="@null" />

                    <Button
                        android:id="@+id/btnRecalculateSensi"
                        android:layout_width="match_parent"
                        android:layout_height="44dp"
                        android:layout_marginTop="10dp"
                        android:background="@drawable/bg_neon_button"
                        android:text="SALIN SENSITIVITAS KE CLIPBOARD"
                        android:textColor="#090C14"
                        android:textSize="12sp"
                        android:textStyle="bold"
                        app:backgroundTint="@null" />
                </LinearLayout>

            </LinearLayout>
        </ScrollView>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="64dp"
            android:background="#0D121E"
            android:gravity="center"
            android:orientation="horizontal"
            android:paddingHorizontal="12dp">

            <Button
                android:id="@+id/navBooster"
                android:layout_width="0dp"
                android:layout_height="44dp"
                android:layout_weight="1"
                android:background="@drawable/bg_cyber_card_active"
                android:text="BOOSTER"
                android:textColor="#00F5D4"
                android:textSize="12sp"
                android:textStyle="bold"
                app:backgroundTint="@null" />

            <Button
                android:id="@+id/navTools"
                android:layout_width="0dp"
                android:layout_height="44dp"
                android:layout_marginHorizontal="8dp"
                android:layout_weight="1"
                android:background="@drawable/bg_cyber_card"
                android:text="TOOLS"
                android:textColor="#94A3B8"
                android:textSize="12sp"
                android:textStyle="bold"
                app:backgroundTint="@null" />

            <Button
                android:id="@+id/navSensi"
                android:layout_width="0dp"
                android:layout_height="44dp"
                android:layout_weight="1"
                android:background="@drawable/bg_cyber_card"
                android:text="SENSITIVITAS"
                android:textColor="#94A3B8"
                android:textSize="12sp"
                android:textStyle="bold"
                app:backgroundTint="@null" />
        </LinearLayout>
    </LinearLayout>

    <LinearLayout
        android:id="@+id/overlayLaunch"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="#F2070A12"
        android:gravity="center"
        android:orientation="vertical"
        android:padding="28dp"
        android:visibility="gone">

        <ImageView
            android:id="@+id/ivLaunchSpin"
            android:layout_width="110dp"
            android:layout_height="110dp"
            android:src="@drawable/ic_pidzx_logo" />

        <TextView
            android:id="@+id/tvLaunchTitle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:letterSpacing="0.08"
            android:text="PIDZX SHIZUKU LAUNCHING..."
            android:textColor="#00F5D4"
            android:textSize="18sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/tvLaunchStep"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:text="Mengaktifkan Target Grafik: PIXEL &amp; Drag 80%..."
            android:textColor="#E2E8F0"
            android:textSize="13sp" />

        <ProgressBar
            android:id="@+id/pbLaunchProgress"
            style="?android:attr/progressBarStyleHorizontal"
            android:layout_width="240dp"
            android:layout_height="10dp"
            android:layout_marginTop="18dp"
            android:max="100"
            android:progress="0"
            android:progressTint="#00F5D4" />
    </LinearLayout>

</FrameLayout>
""")

write_file("app/src/main/java/com/pidzx/booster/MainActivity.kt", """
package com.pidzx.booster

import android.animation.ObjectAnimator
import android.animation.ValueAnimator
import android.app.ActivityManager
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.pm.PackageManager
import android.net.wifi.WifiManager
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.util.DisplayMetrics
import android.view.View
import android.view.WindowManager
import android.view.animation.AccelerateDecelerateInterpolator
import android.view.animation.LinearInterpolator
import android.widget.Button
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.ProgressBar
import android.widget.ScrollView
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.google.android.material.snackbar.Snackbar
import com.google.android.material.switchmaterial.SwitchMaterial
import rikka.shizuku.Shizuku
import java.io.BufferedReader
import java.io.InputStreamReader
import kotlin.math.roundToInt

class MainActivity : AppCompatActivity() {

    private lateinit var pageBooster: ScrollView
    private lateinit var pageTools: ScrollView
    private lateinit var pageSensi: ScrollView

    private lateinit var navBooster: Button
    private lateinit var navTools: Button
    private lateinit var navSensi: Button

    private lateinit var tvShizukuStatus: TextView
    private lateinit var btnRequestShizuku: Button
    private lateinit var tvRamPercent: TextView
    private lateinit var tvBoostState: TextView
    private lateinit var tvDeviceSpecSummary: TextView
    private lateinit var tvActiveModulesCount: TextView
    private lateinit var tvEngineLog: TextView
    private lateinit var viewPulseRing: View

    private lateinit var swPixelMode: SwitchMaterial
    private lateinit var swDrag80: SwitchMaterial
    private lateinit var swSmoothScreen: SwitchMaterial
    private lateinit var swSmoothFps: SwitchMaterial
    private lateinit var swClean: SwitchMaterial
    private lateinit var swNetStabilizer: SwitchMaterial

    private var wifiLowLatencyLock: WifiManager.WifiLock? = null
    private var recommendedDpiValue = 480

    private val shizukuPermissionListener = Shizuku.OnRequestPermissionResultListener { requestCode, grantResult ->
        if (requestCode == 1001) {
            updateShizukuUI()
            if (grantResult == PackageManager.PERMISSION_GRANTED) {
                appendLog("SHIZUKU TERHUBUNG! Semua perintah Grafik Pixel & Drag 80% siap.")
                showBanner("Shizuku Diizinkan! Fitur sistem aktif penuh.")
            } else {
                showBanner("Izin Shizuku ditolak.")
            }
        }
    }

    private val binderReceivedListener = Shizuku.OnBinderReceivedListener {
        runOnUiThread { updateShizukuUI() }
    }

    private val binderDeadListener = Shizuku.OnBinderDeadListener {
        runOnUiThread { updateShizukuUI() }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        Shizuku.addRequestPermissionResultListener(shizukuPermissionListener)
        Shizuku.addBinderReceivedListener(binderReceivedListener)
        Shizuku.addBinderDeadListener(binderDeadListener)

        bindViews()
        setupNavigation()
        startPulseAnimation()
        updateShizukuUI()
        detectHardwareAndCalculateSensi()
        updateRamStats()
        checkInstalledGames()
        setupToolsListeners()
        setupLauncherListeners()
    }

    override fun onDestroy() {
        super.onDestroy()
        Shizuku.removeRequestPermissionResultListener(shizukuPermissionListener)
        Shizuku.removeBinderReceivedListener(binderReceivedListener)
        Shizuku.removeBinderDeadListener(binderDeadListener)
    }

    private fun bindViews() {
        pageBooster = findViewById(R.id.pageBooster)
        pageTools = findViewById(R.id.pageTools)
        pageSensi = findViewById(R.id.pageSensi)

        navBooster = findViewById(R.id.navBooster)
        navTools = findViewById(R.id.navTools)
        navSensi = findViewById(R.id.navSensi)

        tvShizukuStatus = findViewById(R.id.tvShizukuStatus)
        btnRequestShizuku = findViewById(R.id.btnRequestShizuku)
        tvRamPercent = findViewById(R.id.tvRamPercent)
        tvBoostState = findViewById(R.id.tvBoostState)
        tvDeviceSpecSummary = findViewById(R.id.tvDeviceSpecSummary)
        tvActiveModulesCount = findViewById(R.id.tvActiveModulesCount)
        tvEngineLog = findViewById(R.id.tvEngineLog)
        viewPulseRing = findViewById(R.id.viewPulseRing)

        swPixelMode = findViewById(R.id.swPixelMode)
        swDrag80 = findViewById(R.id.swDrag80)
        swSmoothScreen = findViewById(R.id.swSmoothScreen)
        swSmoothFps = findViewById(R.id.swSmoothFps)
        swClean = findViewById(R.id.swClean)
        swNetStabilizer = findViewById(R.id.swNetStabilizer)
    }

    private fun isShizukuReady(): Boolean {
        return try {
            Shizuku.pingBinder() && Shizuku.checkSelfPermission() == PackageManager.PERMISSION_GRANTED
        } catch (_: Exception) {
            false
        }
    }

    private fun updateShizukuUI() {
        try {
            if (!Shizuku.pingBinder()) {
                tvShizukuStatus.text = "SHIZUKU: BELUM BERJALAN"
                tvShizukuStatus.setTextColor(0xFFFF2A85.toInt())
                btnRequestShizuku.text = "CEK SHIZUKU"
            } else if (Shizuku.checkSelfPermission() == PackageManager.PERMISSION_GRANTED) {
                tvShizukuStatus.text = "SHIZUKU: AKTIF & TERHUBUNG"
                tvShizukuStatus.setTextColor(0xFF00F5D4.toInt())
                btnRequestShizuku.text = "AKTIF ✓"
            } else {
                tvShizukuStatus.text = "SHIZUKU: SIAP DIIZINKAN"
                tvShizukuStatus.setTextColor(0xFFFFB703.toInt())
                btnRequestShizuku.text = "IZIN SHIZUKU"
            }
        } catch (_: Exception) {
            tvShizukuStatus.text = "SHIZUKU: TIDAK TERDETEKSI"
        }

        btnRequestShizuku.setOnClickListener {
            try {
                if (!Shizuku.pingBinder()) {
                    showBanner("Buka aplikasi Shizuku terlebih dahulu dan jalankan layanannya!")
                } else if (Shizuku.checkSelfPermission() != PackageManager.PERMISSION_GRANTED) {
                    Shizuku.requestPermission(1001)
                } else {
                    showBanner("Shizuku sudah aktif penuh di PidzX!")
                }
            } catch (_: Exception) {
                showBanner("Instal & jalankan aplikasi Shizuku terlebih dahulu.")
            }
        }
    }

    private fun runShizukuCommand(cmd: String): String {
        return try {
            if (isShizukuReady()) {
                val method = Shizuku::class.java.getDeclaredMethod(
                    "newProcess",
                    Array<String>::class.java,
                    Array<String>::class.java,
                    String::class.java
                )
                method.isAccessible = true
                val process = method.invoke(null, arrayOf("sh", "-c", cmd), null, null) as Process
                val reader = BufferedReader(InputStreamReader(process.inputStream))
                val output = reader.readText()
                process.waitFor()
                output
            } else {
                val process = Runtime.getRuntime().exec(arrayOf("sh", "-c", cmd))
                val reader = BufferedReader(InputStreamReader(process.inputStream))
                val output = reader.readText()
                process.waitFor()
                output
            }
        } catch (e: Exception) {
            "ERR: ${e.message}"
        }
    }

    private fun setupNavigation() {
        navBooster.setOnClickListener { switchTab(0) }
        navTools.setOnClickListener { switchTab(1) }
        navSensi.setOnClickListener { switchTab(2) }
    }

    private fun switchTab(index: Int) {
        pageBooster.visibility = if (index == 0) View.VISIBLE else View.GONE
        pageTools.visibility = if (index == 1) View.VISIBLE else View.GONE
        pageSensi.visibility = if (index == 2) View.VISIBLE else View.GONE

        val buttons = listOf(navBooster, navTools, navSensi)
        buttons.forEachIndexed { idx, btn ->
            if (idx == index) {
                btn.setBackgroundResource(R.drawable.bg_cyber_card_active)
                btn.setTextColor(0xFF00F5D4.toInt())
            } else {
                btn.setBackgroundResource(R.drawable.bg_cyber_card)
                btn.setTextColor(0xFF94A3B8.toInt())
            }
        }
    }

    private fun startPulseAnimation() {
        val scaleX = ObjectAnimator.ofFloat(viewPulseRing, "scaleX", 0.94f, 1.06f).apply {
            duration = 1300
            repeatMode = ValueAnimator.REVERSE
            repeatCount = ValueAnimator.INFINITE
            interpolator = AccelerateDecelerateInterpolator()
        }
        val scaleY = ObjectAnimator.ofFloat(viewPulseRing, "scaleY", 0.94f, 1.06f).apply {
            duration = 1300
            repeatMode = ValueAnimator.REVERSE
            repeatCount = ValueAnimator.INFINITE
            interpolator = AccelerateDecelerateInterpolator()
        }
        scaleX.start()
        scaleY.start()

        findViewById<LinearLayout>(R.id.btnCoreBoost).setOnClickListener {
            performDeepCleanAndBoost()
        }
    }

    private fun applyPixelGraphicsMode(enable: Boolean) {
        val metrics = DisplayMetrics()
        @Suppress("DEPRECATION")
        windowManager.defaultDisplay.getRealMetrics(metrics)
        val nativeW = metrics.widthPixels
        val nativeH = metrics.heightPixels

        if (enable) {
            if (!isShizukuReady()) {
                swPixelMode.isChecked = false
                showBanner("Aktifkan & Izinkan Shizuku terlebih dahulu di pojok kanan atas!")
                return
            }

            val pixelW = ((nativeW * 0.65) / 2).roundToInt() * 2
            val pixelH = ((nativeH * 0.65) / 2).roundToInt() * 2

            runShizukuCommand("cmd game mode performance com.dts.freefireth")
            runShizukuCommand("cmd game mode performance com.dts.freefiremax")
            runShizukuCommand("cmd game set --mode performance --downscale 0.65 com.dts.freefireth")
            runShizukuCommand("cmd game set --mode performance --downscale 0.65 com.dts.freefiremax")
            runShizukuCommand("wm size ${pixelW}x${pixelH}")

            appendLog("SHIZUKU PIXEL MODE AKTIF: Resolusi diubah ke ${pixelW}x${pixelH} (Downscale 0.65x).")
            showBanner("Grafik Pixel (${pixelW}x${pixelH}) Aktif via Shizuku!")
        } else {
            if (isShizukuReady()) {
                runShizukuCommand("wm size reset")
                runShizukuCommand("cmd game mode standard com.dts.freefireth")
                runShizukuCommand("cmd game mode standard com.dts.freefiremax")
            }
            appendLog("PIXEL MODE NONAKTIF: Resolusi dikembalikan ke standar.")
            showBanner("Resolusi dikembalikan ke normal.")
        }
    }

    private fun setupToolsListeners() {
        val cards = mapOf(
            swPixelMode to findViewById<LinearLayout>(R.id.cardPixelMode),
            swDrag80 to findViewById<LinearLayout>(R.id.cardDrag80),
            swSmoothScreen to findViewById<LinearLayout>(R.id.cardSmoothScreen),
            swSmoothFps to findViewById<LinearLayout>(R.id.cardSmoothFps),
            swClean to findViewById<LinearLayout>(R.id.cardClean),
            swNetStabilizer to findViewById<LinearLayout>(R.id.cardNetStabilizer)
        )

        fun animateCard(view: View, active: Boolean) {
            view.setBackgroundResource(if (active) R.drawable.bg_cyber_card_active else R.drawable.bg_cyber_card)
            view.animate().scaleX(1.02f).scaleY(1.02f).setDuration(130).withEndAction {
                view.animate().scaleX(1.0f).scaleY(1.0f).setDuration(130).start()
            }.start()
            updateActiveModulesCounter()
        }

        swPixelMode.setOnCheckedChangeListener { _, isChecked ->
            animateCard(cards[swPixelMode]!!, isChecked)
            applyPixelGraphicsMode(isChecked)
        }

        swDrag80.setOnCheckedChangeListener { _, isChecked ->
            animateCard(cards[swDrag80]!!, isChecked)
            if (isChecked) {
                if (isShizukuReady()) {
                    runShizukuCommand("settings put system pointer_speed 7")
                }
                appendLog("DRAG 80% AKTIF: pointer_speed +7 diterapkan via Shizuku.")
                showBanner("Drag 80% aktif! Geseran layar & tombol tembak lebih licin.")
            } else {
                if (isShizukuReady()) {
                    runShizukuCommand("settings put system pointer_speed 0")
                }
                appendLog("Drag 80% dimatikan.")
            }
        }

        swSmoothScreen.setOnCheckedChangeListener { _, isChecked ->
            animateCard(cards[swSmoothScreen]!!, isChecked)
            if (isChecked) {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                    val maxMode = display?.supportedModes?.maxByOrNull { it.refreshRate }
                    if (maxMode != null) {
                        val params = window.attributes
                        params.preferredDisplayModeId = maxMode.modeId
                        window.attributes = params
                    }
                }
                if (isShizukuReady()) {
                    runShizukuCommand("settings put global window_animation_scale 0.5")
                    runShizukuCommand("settings put global transition_animation_scale 0.5")
                    runShizukuCommand("settings put global animator_duration_scale 0.5")
                }
                appendLog("SMOOTH SCREEN AKTIF: Refresh rate layar dikunci maksimal.")
                showBanner("Smooth Screen aktif!")
            } else {
                appendLog("Smooth Screen dimatikan.")
            }
        }

        swSmoothFps.setOnCheckedChangeListener { _, isChecked ->
            animateCard(cards[swSmoothFps]!!, isChecked)
            if (isChecked) {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                    window.setSustainedPerformanceMode(true)
                }
                if (isShizukuReady()) {
                    runShizukuCommand("cmd game mode performance com.dts.freefireth")
                    runShizukuCommand("cmd game mode performance com.dts.freefiremax")
                }
                window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
                appendLog("SMOOTH FPS AKTIF: Game Mode Performance dikunci.")
                showBanner("Smooth FPS aktif! Frame rate lebih stabil.")
            } else {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                    window.setSustainedPerformanceMode(false)
                }
                appendLog("Smooth FPS dimatikan.")
            }
        }

        swClean.setOnCheckedChangeListener { _, isChecked ->
            animateCard(cards[swClean]!!, isChecked)
            if (isChecked) {
                performDeepCleanAndBoost()
            }
        }

        swNetStabilizer.setOnCheckedChangeListener { _, isChecked ->
            animateCard(cards[swNetStabilizer]!!, isChecked)
            if (isChecked) {
                try {
                    val wifiMgr = applicationContext.getSystemService(Context.WIFI_SERVICE) as WifiManager
                    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                        wifiLowLatencyLock = wifiMgr.createWifiLock(
                            WifiManager.WIFI_MODE_FULL_LOW_LATENCY,
                            "PidzXLowLatency"
                        )
                        wifiLowLatencyLock?.acquire()
                    }
                } catch (_: Exception) {
                }
                if (isShizukuReady()) {
                    runShizukuCommand("settings put global wifi_sleep_policy 2")
                }
                appendLog("NETWORK LOW-LATENCY AKTIF: Prioritas WiFi diaktifkan.")
                showBanner("Low Latency Network aktif!")
            } else {
                try {
                    if (wifiLowLatencyLock?.isHeld == true) wifiLowLatencyLock?.release()
                } catch (_: Exception) {
                }
                appendLog("Network Stabilizer dimatikan.")
            }
        }

        findViewById<Button>(R.id.btnResetResolution).setOnClickListener {
            swPixelMode.isChecked = false
            if (isShizukuReady()) {
                runShizukuCommand("wm size reset")
                runShizukuCommand("wm density reset")
                showBanner("Resolusi & DPI layar di-reset ke bawaan pabrik via Shizuku.")
            } else {
                showBanner("Aktifkan Shizuku terlebih dahulu.")
            }
        }
    }

    private fun updateActiveModulesCounter() {
        val switches = listOf(swPixelMode, swDrag80, swSmoothScreen, swSmoothFps, swClean, swNetStabilizer)
        val activeCount = switches.count { it.isChecked }
        tvActiveModulesCount.text = "$activeCount/6 Modul Aktif • Target Grafik: PIXEL"
    }

    private fun performDeepCleanAndBoost() {
        val am = getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
        val packages = packageManager.getInstalledApplications(0)
        var cleanedCount = 0
        for (pkg in packages) {
            if (pkg.packageName != packageName &&
                pkg.packageName != "com.dts.freefireth" &&
                pkg.packageName != "com.dts.freefiremax"
            ) {
                try {
                    am.killBackgroundProcesses(pkg.packageName)
                    cleanedCount++
                } catch (_: Exception) {
                }
            }
        }
        if (isShizukuReady()) {
            runShizukuCommand("pm trim-caches 512M")
        }
        System.gc()
        tvBoostState.text = "OPTIMIZED!"
        updateRamStats()
        appendLog("SHIZUKU DEEP CLEAN: $cleanedCount proses latar belakang & cache dibersihkan.")
        showBanner("Boost Berhasil! Memori & Cache dibersihkan.")
    }

    private fun updateRamStats() {
        val am = getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
        val memInfo = ActivityManager.MemoryInfo()
        am.getMemoryInfo(memInfo)
        val usedPercent = (((memInfo.totalMem - memInfo.availMem).toDouble() / memInfo.totalMem.toDouble()) * 100).roundToInt()
        val totalGb = (memInfo.totalMem / (1024.0 * 1024.0 * 1024.0) * 10).roundToInt() / 10.0
        val availGb = (memInfo.availMem / (1024.0 * 1024.0 * 1024.0) * 10).roundToInt() / 10.0

        tvRamPercent.text = "$usedPercent%"
        tvDeviceSpecSummary.text = "${Build.MANUFACTURER.uppercase()} ${Build.MODEL} • RAM Tersedia ${availGb}GB / ${totalGb}GB"
    }

    private fun detectHardwareAndCalculateSensi() {
        val am = getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
        val memInfo = ActivityManager.MemoryInfo()
        am.getMemoryInfo(memInfo)
        val totalRamGb = (memInfo.totalMem / (1024.0 * 1024.0 * 1024.0)).roundToInt()

        val metrics = DisplayMetrics()
        @Suppress("DEPRECATION")
        windowManager.defaultDisplay.getRealMetrics(metrics)
        val nativeDpi = metrics.densityDpi
        val widthPx = metrics.widthPixels

        val baseOffset = when {
            totalRamGb <= 3 -> 12
            totalRamGb <= 4 -> 8
            totalRamGb <= 6 -> 4
            else -> 0
        }

        val generalSensi = (182 + baseOffset).coerceIn(165, 200)
        val redDot = (176 + baseOffset).coerceIn(160, 198)
        val scope2x = (170 + baseOffset).coerceIn(155, 195)
        val scope4x = (164 + baseOffset).coerceIn(150, 190)
        val awm = (108 + (baseOffset / 2)).coerceIn(95, 130)
        val freeLook = (145 + baseOffset).coerceIn(130, 175)

        val fireButtonSize = when {
            widthPx >= 1080 && totalRamGb >= 6 -> 46
            totalRamGb <= 4 -> 52
            else -> 48
        }

        recommendedDpiValue = when {
            nativeDpi <= 320 -> 440
            nativeDpi <= 440 -> 520
            else -> 560
        }

        findViewById<TextView>(R.id.tvDetectedPhoneName).text =
            "HP Terdeteksi: ${Build.MANUFACTURER.uppercase()} ${Build.MODEL}"
        findViewById<TextView>(R.id.tvDetectedPhoneDetail).text =
            "RAM: ${totalRamGb}GB | Resolusi: ${metrics.widthPixels}x${metrics.heightPixels} | DPI Bawaan: $nativeDpi"

        findViewById<TextView>(R.id.tvSensiFireButton).text = "Tombol Tembak: $fireButtonSize%"
        findViewById<TextView>(R.id.tvSensiGeneral).text = "Lihat Sekitar: $generalSensi"
        findViewById<TextView>(R.id.tvSensiDpi).text = "DPI: $recommendedDpiValue (Aman & Licin)"
        findViewById<TextView>(R.id.tvSensiScopes).text =
            "Red Dot Sight: $redDot\n2x Scope: $scope2x\n4x Scope: $scope4x\nAWM Scope: $awm\nLihat Sekeliling (Free Look): $freeLook"

        findViewById<Button>(R.id.btnApplyDpiShizuku).setOnClickListener {
            if (isShizukuReady()) {
                runShizukuCommand("wm density $recommendedDpiValue")
                showBanner("DPI $recommendedDpiValue berhasil diterapkan langsung via Shizuku!")
            } else {
                showBanner("Aktifkan & Izinkan Shizuku terlebih dahulu!")
            }
        }

        findViewById<Button>(R.id.btnRecalculateSensi).setOnClickListener {
            val summary = "PidzX Sensi (${Build.MODEL}): Tombol Tembak $fireButtonSize% | Lihat Sekitar $generalSensi | Red Dot $redDot | 2x $scope2x | 4x $scope4x | DPI $recommendedDpiValue"
            val clipboard = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
            clipboard.setPrimaryClip(ClipData.newPlainText("PidzX Sensitivity", summary))
            showBanner("Sensitivitas untuk ${Build.MODEL} berhasil disalin!")
        }
    }

    private fun isPackageInstalled(pkg: String): Boolean {
        return try {
            packageManager.getPackageInfo(pkg, 0)
            true
        } catch (_: Exception) {
            false
        }
    }

    private fun checkInstalledGames() {
        val ffInstalled = isPackageInstalled("com.dts.freefireth")
        val ffMaxInstalled = isPackageInstalled("com.dts.freefiremax")

        findViewById<TextView>(R.id.tvStatusFF).text =
            if (ffInstalled) "com.dts.freefireth • Terinstal & Siap Boost" else "com.dts.freefireth • Belum Terinstal di HP"
        findViewById<TextView>(R.id.tvStatusFFMax).text =
            if (ffMaxInstalled) "com.dts.freefiremax • Terinstal & Siap Boost" else "com.dts.freefiremax • Belum Terinstal di HP"
    }

    private fun setupLauncherListeners() {
        findViewById<Button>(R.id.btnLaunchFF).setOnClickListener {
            launchGameWithBoostAnimation("com.dts.freefireth", "Free Fire")
        }
        findViewById<Button>(R.id.btnLaunchFFMax).setOnClickListener {
            launchGameWithBoostAnimation("com.dts.freefiremax", "Free Fire MAX")
        }
    }

    private fun launchGameWithBoostAnimation(targetPackage: String, gameLabel: String) {
        val launchIntent = packageManager.getLaunchIntentForPackage(targetPackage)
        if (launchIntent == null) {
            showBanner("$gameLabel ($targetPackage) tidak ditemukan di perangkat ini.")
            return
        }

        val overlay = findViewById<LinearLayout>(R.id.overlayLaunch)
        val ivSpin = findViewById<ImageView>(R.id.ivLaunchSpin)
        val tvTitle = findViewById<TextView>(R.id.tvLaunchTitle)
        val tvStep = findViewById<TextView>(R.id.tvLaunchStep)
        val pbProgress = findViewById<ProgressBar>(R.id.pbLaunchProgress)

        overlay.visibility = View.VISIBLE
        tvTitle.text = "LAUNCHING $gameLabel..."
        pbProgress.progress = 0

        val rotateAnim = ObjectAnimator.ofFloat(ivSpin, "rotation", 0f, 360f).apply {
            duration = 900
            repeatCount = ValueAnimator.INFINITE
            interpolator = LinearInterpolator()
        }
        rotateAnim.start()

        val handler = Handler(Looper.getMainLooper())
        handler.postDelayed({
            pbProgress.progress = 35
            tvStep.text = "Membersihkan RAM & Cache via Shizuku..."
            performDeepCleanAndBoost()
        }, 450)

        handler.postDelayed({
            pbProgress.progress = 75
            tvStep.text = "Menerapkan Target Grafik: PIXEL & Drag 80%..."
            if (swPixelMode.isChecked) {
                applyPixelGraphicsMode(true)
            }
        }, 1050)

        handler.postDelayed({
            pbProgress.progress = 100
            tvStep.text = "PIDZX SHIZUKU AKTIF! Membuka $gameLabel..."
        }, 1550)

        handler.postDelayed({
            rotateAnim.cancel()
            overlay.visibility = View.GONE
            startActivity(launchIntent)
        }, 1950)
    }

    private fun appendLog(message: String) {
        tvEngineLog.text = "> $message"
    }

    private fun showBanner(message: String) {
        Snackbar.make(findViewById(android.R.id.content), message, Snackbar.LENGTH_SHORT)
            .setBackgroundTint(0xFF141928.toInt())
            .setTextColor(0xFF00F5D4.toInt())
            .show()
    }
}
""")
