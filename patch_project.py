#!/usr/bin/env python3
"""
File: patch_project.py
Project: Onni Browser (com.onni.browser)
Purpose: Standalone post-build_tree patcher updating UI layouts and Kotlin logic
         for:
         1. Bigger centered 220dp x 220dp rounded (32dp) splash logo
         2. True center alignment for all empty states (History, Bookmarks, Downloads)
         3. Separate 2-page ViewPager2 for Site History & Watch History
         4. Custom SwipeableBottomBar overriding onInterceptTouchEvent to drive
            ViewPager2 fakeDrag and auto-create new Start Page tabs on edge swipes
"""

from pathlib import Path

PATCHES: dict[str, str] = {
    "app/src/main/res/drawable/bg_splash_logo_rounded.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#141720" />
    <corners android:radius="32dp" />
</shape>
""",

    "app/src/main/res/layout/activity_splash.xml": """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#12151E"
    android:gravity="center">

    <LinearLayout
        android:id="@+id/splashBrandContainer"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:gravity="center"
        android:orientation="vertical"
        android:alpha="0"
        android:scaleX="0.78"
        android:scaleY="0.78">

        <FrameLayout
            android:layout_width="220dp"
            android:layout_height="220dp"
            android:background="@drawable/bg_splash_logo_rounded"
            android:clipToOutline="true">

            <ImageView
                android:id="@+id/ivSplashLogo"
                android:layout_width="220dp"
                android:layout_height="220dp"
                android:contentDescription="Onni Logo"
                android:scaleType="centerCrop"
                android:src="@drawable/ic_onni_logo" />
        </FrameLayout>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:letterSpacing="0.2"
            android:text="ONNI"
            android:textAlignment="center"
            android:textColor="#F5F7FA"
            android:textSize="22sp"
            android:textStyle="bold" />
    </LinearLayout>
</FrameLayout>
""",

    "app/src/main/java/com/onni/browser/SwipeableBottomBar.kt": """/**
 * File: app/src/main/java/com/onni/browser/SwipeableBottomBar.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Custom LinearLayout subclass that intercepts horizontal drags so
 *          child buttons (Back, Home, Menu, Downloads, Tabs) still receive
 *          normal taps while horizontal swipes smoothly drive ViewPager2.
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

    "app/src/main/res/layout/activity_main.xml": """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/mainRoot"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#141720">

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
""",

    "app/src/main/java/com/onni/browser/MainActivity.kt": """/**
 * File: app/src/main/java/com/onni/browser/MainActivity.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Core browser host with SwipeableBottomBar horizontal fake-drag
 *          tab switching (20dp rounded cards, 0.93f scale, #0D0F14 gap),
 *          instant edge-swipe new Start Page tab creation, and video detection.
 */
package com.onni.browser

import android.annotation.SuppressLint
import android.app.DownloadManager
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.graphics.Color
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
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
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

    private val settingsLauncher = registerForActivityResult(
        ActivityResultContracts.StartActivityForResult()
    ) { result ->
        if (result.resultCode == RESULT_OK) {
            when (result.data?.getStringExtra("action")) {
                "history" -> DialogsAndScreens.showDualHistoryDialog(this, startOnVideos = false)
                "video_history" -> DialogsAndScreens.showDualHistoryDialog(this, startOnVideos = true)
                "bookmarks" -> DialogsAndScreens.showBookmarksDialog(this)
                "downloads" -> DialogsAndScreens.showDownloadsDialog(this)
            }
        }
    }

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
        setupBottomBarSwipeGesture()
        setupBackNavigation()

        intent?.data?.toString()?.let { if (it.startsWith("http")) loadUrlInCurrentTab(it) }
        updateChromeUI()
    }

    private fun setupViewPager() {
        tabAdapter = TabPagerAdapter()
        binding.tabViewPager.adapter = tabAdapter
        binding.tabViewPager.offscreenPageLimit = 2
        binding.tabViewPager.isUserInputEnabled = false
        binding.tabViewPager.setBackgroundColor(Color.parseColor("#0D0F14"))

        binding.tabViewPager.setPageTransformer { page, position ->
            val absPos = abs(position).coerceAtMost(1f)
            val scale = 1f - (0.07f * absPos)
            page.scaleY = scale
            page.scaleX = scale
            page.translationX = -position * 26f
            page.alpha = 1f - (0.18f * absPos)
        }

        binding.tabViewPager.registerOnPageChangeCallback(object : ViewPager2.OnPageChangeCallback() {
            override fun onPageSelected(position: Int) { updateChromeUI() }
        })
    }

    private fun setupBottomBarSwipeGesture() {
        var fakeDragging = false
        binding.bottomNavBar.onDragStart = {
            fakeDragging = binding.tabViewPager.beginFakeDrag()
            fakeDragging
        }
        binding.bottomNavBar.onDragBy = { dx ->
            if (fakeDragging) {
                binding.tabViewPager.fakeDragBy(dx)
            }
        }
        binding.bottomNavBar.onDragEnd = { totalDx ->
            if (fakeDragging) {
                binding.tabViewPager.endFakeDrag()
                fakeDragging = false
            }
            val current = binding.tabViewPager.currentItem
            val threshold = 110f
            if (totalDx < -threshold && current == activeTabs.lastIndex) {
                createNewTab(isPrivate = isPrivateMode, switchTo = true)
            } else if (totalDx > threshold && current == 0) {
                createNewTab(isPrivate = isPrivateMode, switchTo = true, insertAtStart = true)
            }
        }
    }

    private fun setupTopBar() {
        binding.etTopUrl.setOnEditorActionListener { v, actionId, _ ->
            if (actionId == EditorInfo.IME_ACTION_GO || actionId == EditorInfo.IME_ACTION_SEARCH) {
                val input = v.text.toString().trim()
                if (input.isNotEmpty()) loadUrlInCurrentTab(resolveUrl(input))
                true
            } else false
        }
        binding.btnReload.setOnClickListener { currentWebView()?.reload() }
    }

    private fun setupBottomBar() {
        binding.btnBack.setOnClickListener {
            val wv = currentWebView()
            if (wv != null && wv.canGoBack()) wv.goBack() else showStartPageInCurrentTab()
        }
        binding.btnHome.setOnClickListener { showStartPageInCurrentTab() }
        binding.btnMenu.setOnClickListener {
            binding.menuPinkDot.visibility = View.GONE
            DialogsAndScreens.showGlassMenuSheet(this)
        }
        binding.btnDownloads.setOnClickListener { DialogsAndScreens.showDownloadsDialog(this) }
        binding.btnTabs.setOnClickListener { DialogsAndScreens.showTabGridDialog(this) }
    }

    private fun setupBackNavigation() {
        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                val wv = currentWebView()
                val tab = currentTab()
                if (tab != null && !tab.isStartPage && wv?.canGoBack() == true) wv.goBack()
                else if (tab != null && !tab.isStartPage) showStartPageInCurrentTab()
                else { isEnabled = false; onBackPressedDispatcher.onBackPressed() }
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
        val tab = currentTab() ?: return
        tab.url = url; tab.isStartPage = false; tab.lastUpdated = System.currentTimeMillis()
        tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
        updateChromeUI()
    }

    private fun showStartPageInCurrentTab() {
        val tab = currentTab() ?: return
        tab.isStartPage = true; tab.title = "Start Page"; tab.url = ""
        tabAdapter.notifyItemChanged(binding.tabViewPager.currentItem)
        updateChromeUI()
    }

    fun createNewTab(url: String? = null, isPrivate: Boolean = false, switchTo: Boolean = true, insertAtStart: Boolean = false) {
        if (switchTo) isPrivateMode = isPrivate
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
            binding.tabViewPager.setCurrentItem(if (insertAtStart) 0 else targetList.lastIndex, true)
        }
        updateChromeUI()
    }

    fun switchToTab(index: Int, privateList: Boolean) {
        if (isPrivateMode != privateList) {
            isPrivateMode = privateList
            if (isPrivateMode && privateTabs.isEmpty()) privateTabs.add(BrowserTab(isPrivate = true))
            tabAdapter.notifyDataSetChanged()
        }
        if (index in activeTabs.indices) binding.tabViewPager.setCurrentItem(index, false)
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
    }

    fun updateChromeUI() {
        val tab = currentTab()
        val isStart = tab?.isStartPage ?: true
        binding.topUrlBar.visibility = if (isStart) View.GONE else View.VISIBLE
        if (!isStart && tab != null) binding.etTopUrl.setText(tab.url)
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
            putExtra(Intent.EXTRA_TEXT, text); type = "text/plain"
        }, "Share via"))
    }

    private fun isVideoUrl(url: String): Boolean {
        val lower = url.lowercase()
        return lower.contains(".mp4") ||
            lower.contains(".m3u8") ||
            lower.contains("youtube.com/watch") ||
            lower.contains("youtu.be/") ||
            lower.contains("vimeo.com/")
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
                val videoUri = Uri.parse("android.resource://$packageName/${R.raw.bg_anime_loop}")
                b.bgVideoView.setVideoURI(videoUri)
                b.bgVideoView.setOnPreparedListener { mp -> mp.isLooping = true; mp.setVolume(0f, 0f); b.bgVideoView.start() }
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
                b.swipeRefreshLayout.setColorSchemeColors(ContextCompat.getColor(this@MainActivity, R.color.onni_accent_cyan))
                b.swipeRefreshLayout.setProgressBackgroundColorSchemeColor(ContextCompat.getColor(this@MainActivity, R.color.onni_surface_elevated))

                val wv = b.webView
                webViewCache[tab.id] = wv
                wv.settings.apply {
                    javaScriptEnabled = true; domStorageEnabled = true; databaseEnabled = !tab.isPrivate
                    mediaPlaybackRequiresUserGesture = false
                    mixedContentMode = WebSettings.MIXED_CONTENT_COMPATIBILITY_MODE
                    userAgentString = if (tab.isDesktopMode) DESKTOP_UA else null
                    useWideViewPort = tab.isDesktopMode; loadWithOverviewMode = tab.isDesktopMode
                }
                wv.webViewClient = object : WebViewClient() {
                    override fun shouldInterceptRequest(view: WebView?, request: WebResourceRequest?): WebResourceResponse? {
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
                        tab.url = loadedUrl; tab.title = view?.title ?: loadedUrl
                        if (!tab.isPrivate && loadedUrl.startsWith("http")) {
                            storage.addHistory(
                                HistoryEntry(title = tab.title, url = loadedUrl, isVideo = isVideoUrl(loadedUrl))
                            )
                        }
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) updateChromeUI()
                    }
                }
                wv.webChromeClient = object : WebChromeClient() {
                    override fun onProgressChanged(view: WebView?, newProgress: Int) {
                        if (binding.tabViewPager.currentItem == holder.bindingAdapterPosition) {
                            binding.pageProgressBar.visibility = if (newProgress in 1..99) View.VISIBLE else View.GONE
                            binding.pageProgressBar.progress = newProgress
                        }
                    }
                }
                wv.setDownloadListener { url, _, cd, mime, _ -> downloadUrl(url, URLUtil.guessFileName(url, cd, mime)) }
                wv.setOnLongClickListener {
                    val extra = wv.hitTestResult.extra
                    if (!extra.isNullOrBlank()) { DialogsAndScreens.showLongPressContextSheet(this@MainActivity, extra); true } else false
                }
                b.swipeRefreshLayout.setOnRefreshListener { wv.reload() }
                if (wv.url != tab.url && tab.url.isNotBlank()) wv.loadUrl(tab.url)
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
 * Purpose: Full-screen dark-glass management screens:
 *          - Separate 2-page ViewPager2 for Site History & Watch History
 *          - Truly centered empty states across History, Bookmarks, and Downloads
 *          - Tab Grid with 3-dot glass popup & Normal/Private toggle
 *          - Glass Menu Sheet & Long-Press 11-Option Sheet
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
import com.onni.browser.databinding.DialogGlassMenuBinding
import com.onni.browser.databinding.DialogTabGridBinding

object DialogsAndScreens {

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
                addView(ImageView(activity).apply {
                    setImageResource(iconRes)
                })
            }
            addView(TextView(activity).apply {
                text = title
                textSize = 18f
                textAlignment = View.TEXT_ALIGNMENT_CENTER
                gravity = Gravity.CENTER
                setTextColor(Color.parseColor("#F5F7FA"))
                setPadding(32, if (iconRes != null) 24 else 0, 32, 8)
                layoutParams = LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    ViewGroup.LayoutParams.WRAP_CONTENT
                )
            })
            if (subtitle != null) {
                addView(TextView(activity).apply {
                    text = subtitle
                    textSize = 13f
                    textAlignment = View.TEXT_ALIGNMENT_CENTER
                    gravity = Gravity.CENTER
                    setTextColor(Color.parseColor("#9AA5B8"))
                    setPadding(32, 0, 32, 0)
                    layoutParams = LinearLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT,
                        ViewGroup.LayoutParams.WRAP_CONTENT
                    )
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
            text = targetUrl; maxLines = 2; textSize = 13f
            setTextColor(Color.parseColor("#4DD0E1"))
            setPadding(16, 12, 16, 16)
        })
        val options = listOf(
            "Open" to { activity.loadUrlInCurrentTab(targetUrl) },
            "Open in new tab" to { activity.createNewTab(targetUrl, false, true) },
            "Open in background tab" to { activity.createNewTab(targetUrl, false, false) },
            "Open in new private tab" to { activity.createNewTab(targetUrl, true, true) },
            "Copy link" to { activity.copyToClipboard("Link", targetUrl) },
            "Copy link text" to { activity.copyToClipboard("Link text", targetUrl) },
            "Download image" to { activity.downloadUrl(targetUrl) },
            "Show image" to { activity.loadUrlInCurrentTab(targetUrl) },
            "Copy image" to { activity.copyToClipboard("Image", targetUrl) },
            "Share image" to { activity.shareText(targetUrl) },
            "Search image via Google Lens" to {
                activity.createNewTab("https://lens.google.com/uploadbyurl?url=${java.net.URLEncoder.encode(targetUrl, "UTF-8")}", false, true)
            }
        )
        container.addView(ListView(activity).apply {
            divider = ColorDrawable(Color.parseColor("#26FFFFFF")); dividerHeight = 1
            adapter = ArrayAdapter(activity, android.R.layout.simple_list_item_1, options.map { it.first })
            setOnItemClickListener { _, _, pos, _ -> options[pos].second.invoke(); sheet.dismiss() }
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
        b.tileHistory.setOnClickListener { sheet.dismiss(); showDualHistoryDialog(activity) }
        b.tileBookmarks.setOnClickListener { sheet.dismiss(); showBookmarksDialog(activity) }
        b.tileSettings.setOnClickListener { sheet.dismiss(); activity.openSettingsScreen() }
        b.rowNewPrivateTab.setOnClickListener { activity.createNewTab(isPrivate = true, switchTo = true); sheet.dismiss() }
        b.switchDesktopSite.setOnCheckedChangeListener { _, _ -> activity.toggleDesktopModeCurrentTab(); sheet.dismiss() }
        b.rowExit.setOnClickListener { sheet.dismiss(); activity.finishAffinity() }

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
                    orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL
                    setPadding(20, 12, 8, 12)
                }
                val title = TextView(parent.context).apply {
                    id = android.R.id.text1; maxLines = 1; textSize = 12f
                    setTextColor(Color.parseColor("#F5F7FA"))
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
                }
                val close = ImageButton(parent.context).apply {
                    id = android.R.id.button1; setBackgroundColor(Color.TRANSPARENT)
                    setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
                    setColorFilter(Color.parseColor("#9AA5B8"))
                }
                header.addView(title); header.addView(close)
                val body = FrameLayout(parent.context).apply {
                    setBackgroundResource(R.drawable.bg_tab_preview_gradient)
                    layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
                        .apply { setMargins(4, 0, 4, 4) }
                }
                body.addView(View(parent.context).apply {
                    setBackgroundColor(Color.parseColor("#66000000"))
                    layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 22, Gravity.BOTTOM)
                })
                card.addView(header); card.addView(body)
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
                holder.itemView.setOnClickListener { activity.switchToTab(position, showingPrivate); dialog.dismiss() }
                holder.itemView.findViewById<ImageButton>(android.R.id.button1).setOnClickListener {
                    activity.closeTab(position, showingPrivate); notifyDataSetChanged()
                }
            }
        }

        b.rvTabGrid.layoutManager = GridLayoutManager(activity, 2)
        b.rvTabGrid.adapter = adapter
        b.btnModeNormal.setOnClickListener { showingPrivate = false; refreshModeUI() }
        b.btnModePrivate.setOnClickListener { showingPrivate = true; refreshModeUI() }
        b.fabNewTab.setOnClickListener { activity.createNewTab(isPrivate = showingPrivate, switchTo = true); dialog.dismiss() }
        b.btnTabMoreMenu.setOnClickListener { anchor ->
            val popupView = LinearLayout(activity).apply {
                orientation = LinearLayout.VERTICAL; setBackgroundResource(R.drawable.bg_popup_glass_card)
                setPadding(16, 16, 16, 16)
            }
            val popup = PopupWindow(popupView, 480, ViewGroup.LayoutParams.WRAP_CONTENT, true)
            fun addRow(iconRes: Int, label: String, color: Int, onClick: () -> Unit) {
                val row = LinearLayout(activity).apply {
                    orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL
                    setPadding(24, 28, 24, 28); setOnClickListener { popup.dismiss(); onClick() }
                }
                row.addView(ImageView(activity).apply { setImageResource(iconRes) })
                row.addView(TextView(activity).apply { text = label; textSize = 14f; setTextColor(color); setPadding(28, 0, 0, 0) })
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
                activity.closeAllTabs(showingPrivate); dialog.dismiss()
            }
            popup.showAsDropDown(anchor, -380, 10)
        }
        refreshModeUI()
        dialog.show()
    }

    // Separate 2-page ViewPager2 for Site History (page 0) & Watch History (page 1)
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
            override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): RecyclerView.ViewHolder {
                val frame = FrameLayout(parent.context).apply {
                    layoutParams = ViewGroup.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT,
                        ViewGroup.LayoutParams.MATCH_PARENT
                    )
                }
                return object : RecyclerView.ViewHolder(frame) {}
            }

            override fun getItemCount(): Int = 2

            override fun onBindViewHolder(holder: RecyclerView.ViewHolder, position: Int) {
                val isVideoPage = position == 1
                val frame = holder.itemView as FrameLayout
                frame.removeAllViews()

                val items = activity.storage.getHistory(isVideoPage)
                    .filter { currentQuery.isBlank() || it.title.contains(currentQuery, true) || it.url.contains(currentQuery, true) }

                if (items.isEmpty()) {
                    frame.addView(
                        buildCenteredEmptyView(
                            activity,
                            R.drawable.ic_empty_history_clock,
                            "No history",
                            if (isVideoPage) "Watched videos will appear here" else "Browsing history will appear here"
                        )
                    )
                } else {
                    val recycler = RecyclerView(activity).apply {
                        layoutManager = LinearLayoutManager(activity)
                        layoutParams = FrameLayout.LayoutParams(
                            ViewGroup.LayoutParams.MATCH_PARENT,
                            ViewGroup.LayoutParams.MATCH_PARENT
                        )
                        adapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
                            override fun onCreateViewHolder(p: ViewGroup, vt: Int) =
                                object : RecyclerView.ViewHolder(FrameLayout(p.context).apply {
                                    layoutParams = RecyclerView.LayoutParams(
                                        ViewGroup.LayoutParams.MATCH_PARENT,
                                        ViewGroup.LayoutParams.WRAP_CONTENT
                                    )
                                }) {}

                            override fun getItemCount() = items.size

                            override fun onBindViewHolder(h: RecyclerView.ViewHolder, idx: Int) {
                                val entry = items[idx]
                                val rowFrame = h.itemView as FrameLayout
                                rowFrame.removeAllViews()
                                rowFrame.addView(
                                    buildGlassCardRow(
                                        activity,
                                        entry.title,
                                        entry.url,
                                        if (isVideoPage) "#FF4081" else "#4DD0E1",
                                        onClick = { activity.loadUrlInCurrentTab(entry.url); dialog.dismiss() },
                                        onDelete = {
                                            val remaining = activity.storage.getHistory(isVideoPage).filterNot { it.id == entry.id }
                                            activity.storage.clearHistory(isVideoPage)
                                            remaining.asReversed().forEach { activity.storage.addHistory(it) }
                                            historyPager.adapter?.notifyItemChanged(position)
                                        }
                                    )
                                )
                            }
                        }
                    }
                    frame.addView(recycler)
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
            orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER; setPadding(44, 18, 44, 18)
            addView(ImageView(activity).apply { setImageResource(R.drawable.ic_menu_hourglass); layoutParams = LinearLayout.LayoutParams(44, 44) })
            addView(TextView(activity).apply { text = "History"; textSize = 13f; setPadding(16, 0, 0, 0); setTextColor(Color.parseColor("#F5F7FA")) })
        }
        val btnVideos = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER; setPadding(44, 18, 44, 18)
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
                        onClick = { activity.loadUrlInCurrentTab(entry.url); dialog.dismiss() },
                        onDelete = { activity.storage.removeBookmark(entry.url); reload() }
                    ))
                }
            }
        }

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 20, 16)
        }
        topBar.addView(ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT); setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#F5F7FA")); setOnClickListener { dialog.dismiss() }
        })
        topBar.addView(TextView(activity).apply {
            text = "Bookmarks"; textSize = 19f; setTypeface(null, Typeface.BOLD); setTextColor(Color.parseColor("#F5F7FA"))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        topBar.addView(TextView(activity).apply {
            text = "+ Add Current"; textSize = 13f; setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#4DD0E1")); setPadding(24, 14, 24, 14)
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

        val localItems = activity.storage.getDownloads().toMutableList()
        fun reload() {
            emptyView.visibility = if (localItems.isEmpty()) View.VISIBLE else View.GONE
            recycler.visibility = if (localItems.isEmpty()) View.GONE else View.VISIBLE
            recycler.adapter = object : RecyclerView.Adapter<RecyclerView.ViewHolder>() {
                override fun onCreateViewHolder(parent: ViewGroup, viewType: Int) =
                    object : RecyclerView.ViewHolder(FrameLayout(parent.context).apply {
                        layoutParams = RecyclerView.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
                    }) {}
                override fun getItemCount() = localItems.size
                override fun onBindViewHolder(holder: RecyclerView.ViewHolder, position: Int) {
                    val entry = localItems[position]
                    val frame = holder.itemView as FrameLayout
                    frame.removeAllViews()
                    frame.addView(buildGlassCardRow(
                        activity, entry.fileName, "Completed • ${entry.url}", "#9AA5B8",
                        onClick = {
                            try { activity.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(entry.url))) }
                            catch (_: Exception) { Toast.makeText(activity, entry.fileName, Toast.LENGTH_SHORT).show() }
                        },
                        onDelete = { localItems.removeAt(position); reload() }
                    ))
                }
            }
        }

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 20, 16)
        }
        topBar.addView(ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT); setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#F5F7FA")); setOnClickListener { dialog.dismiss() }
        })
        topBar.addView(TextView(activity).apply {
            text = "Downloads"; textSize = 19f; setTypeface(null, Typeface.BOLD); setTextColor(Color.parseColor("#F5F7FA"))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        topBar.addView(TextView(activity).apply {
            text = "Clear"; textSize = 13f; setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#EF5350")); setPadding(20, 12, 20, 12)
            setOnClickListener { localItems.clear(); reload(); Toast.makeText(activity, "Downloads cleared", Toast.LENGTH_SHORT).show() }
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


def main() -> None:
    root = Path.cwd()
    for rel_path, content in PATCHES.items():
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print(f"Patched: {rel_path}")
    print(f"\nDone! Updated {len(PATCHES)} files.")


if __name__ == "__main__":
    main()
```

if __name__ == "__main__":
    main()
