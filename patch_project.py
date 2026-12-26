#!/usr/bin/env python3
"""
File: patch_project.py
Project: Onni Browser (com.onni.browser)
Purpose: Post-build_tree patcher applying the 5 polish improvements:
         1. 160dp x 160dp rounded (28dp) splash logo
         2. True Aloha-style bottom-bar fake-drag tab swipe (20dp, 0.93f scale, #0D0F14 gap)
         3. Dual History & Watch History dark-glass cards + centered empty state
         4. Full-screen Bookmarks page
         5. Full-screen Downloads page
"""

from pathlib import Path

PATCHES: dict[str, str] = {
    # ------------------------------------------------------------------
    # 1. DRAWABLES
    # ------------------------------------------------------------------
    "app/src/main/res/drawable/bg_glass_card_item.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#1E2330" />
    <corners android:radius="14dp" />
    <stroke android:width="1dp" android:color="#1FFFFFFF" />
</shape>
""",

    "app/src/main/res/drawable/bg_tab_card_rounded.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#141720" />
    <corners android:radius="20dp" />
</shape>
""",

    "app/src/main/res/drawable/bg_splash_logo_rounded.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#141720" />
    <corners android:radius="28dp" />
</shape>
""",

    # ------------------------------------------------------------------
    # 2. LAYOUTS
    # ------------------------------------------------------------------
    "app/src/main/res/layout/activity_splash.xml": """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#12151E">

    <LinearLayout
        android:id="@+id/splashBrandContainer"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:gravity="center_horizontal"
        android:orientation="vertical"
        android:alpha="0"
        android:scaleX="0.78"
        android:scaleY="0.78">

        <FrameLayout
            android:layout_width="160dp"
            android:layout_height="160dp"
            android:background="@drawable/bg_splash_logo_rounded"
            android:clipToOutline="true">

            <ImageView
                android:id="@+id/ivSplashLogo"
                android:layout_width="160dp"
                android:layout_height="160dp"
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
            android:textColor="#F5F7FA"
            android:textSize="22sp"
            android:textStyle="bold" />
    </LinearLayout>
</FrameLayout>
""",

    # ------------------------------------------------------------------
    # 3. MAIN ACTIVITY (True Aloha-style drag + #0D0F14 gap + 0.93f scale)
    # ------------------------------------------------------------------
    "app/src/main/java/com/onni/browser/MainActivity.kt": """/**
 * File: app/src/main/java/com/onni/browser/MainActivity.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Core browser host with disabled direct ViewPager2 swipe, responsive
 *          bottom-bar fake-drag tab swiping (20dp rounded cards, 0.93f scale,
 *          #0D0F14 inter-card gap), and instant edge-swipe new tab creation.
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
import android.view.MotionEvent
import android.view.View
import android.view.ViewConfiguration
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
            val scale = 1f - (0.07f * absPos) // smoothly scales down to 0.93f
            page.scaleY = scale
            page.scaleX = scale
            page.translationX = -position * 26f // dark #0D0F14 inter-card gap
            page.alpha = 1f - (0.18f * absPos)
        }

        binding.tabViewPager.registerOnPageChangeCallback(object : ViewPager2.OnPageChangeCallback() {
            override fun onPageSelected(position: Int) {
                updateChromeUI()
            }
        })
    }

    @SuppressLint("ClickableViewAccessibility")
    private fun setupBottomBarSwipeGesture() {
        val touchSlop = ViewConfiguration.get(this).scaledTouchSlop
        var startX = 0f
        var lastX = 0f
        var isDragging = false
        var edgeHandled = false

        binding.bottomNavBar.setOnTouchListener { _, event ->
            when (event.actionMasked) {
                MotionEvent.ACTION_DOWN -> {
                    startX = event.rawX
                    lastX = event.rawX
                    isDragging = false
                    edgeHandled = false
                    false
                }
                MotionEvent.ACTION_MOVE -> {
                    val dx = event.rawX - startX
                    if (!isDragging && abs(dx) > touchSlop) {
                        val current = binding.tabViewPager.currentItem
                        if (dx < 0 && current == activeTabs.lastIndex && !edgeHandled) {
                            edgeHandled = true
                            createNewTab(isPrivate = isPrivateMode, switchTo = true)
                            return@setOnTouchListener true
                        } else if (dx > 0 && current == 0 && !edgeHandled) {
                            edgeHandled = true
                            createNewTab(isPrivate = isPrivateMode, switchTo = true, insertAtStart = true)
                            return@setOnTouchListener true
                        }
                        isDragging = binding.tabViewPager.beginFakeDrag()
                    }
                    if (isDragging) {
                        binding.tabViewPager.fakeDragBy(event.rawX - lastX)
                        lastX = event.rawX
                        true
                    } else false
                }
                MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                    if (isDragging) {
                        binding.tabViewPager.endFakeDrag()
                        isDragging = false
                        true
                    } else edgeHandled
                }
                else -> false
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
                            val isVid = loadedUrl.contains("youtube.com/watch") || loadedUrl.contains("vimeo.com") || loadedUrl.endsWith(".mp4")
                            storage.addHistory(HistoryEntry(title = tab.title, url = loadedUrl, isVideo = isVid))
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

    # ------------------------------------------------------------------
    # 4. DIALOGS & FULL-SCREEN PAGES (History Cards, Bookmarks, Downloads)
    # ------------------------------------------------------------------
    "app/src/main/java/com/onni/browser/DialogsAndScreens.kt": """/**
 * File: app/src/main/java/com/onni/browser/DialogsAndScreens.kt
 * Project: Onni Browser (com.onni.browser)
 * Purpose: Full-screen dark-glass management screens (History/Video History cards,
 *          Bookmarks page, Downloads page, Tab Grid, Glass Menu, Long-Press Sheet).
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

    // 3. Full-Screen Dual History with Dark-Glass Cards & Centered Empty State
    fun showDualHistoryDialog(activity: MainActivity, startOnVideos: Boolean = false) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL; setBackgroundColor(Color.parseColor("#141720"))
        }
        var showingVideos = startOnVideos

        val topBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL
            setPadding(16, 16, 16, 16)
        }
        topBar.addView(ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT); setImageResource(android.R.drawable.ic_menu_close_clear_cancel)
            setColorFilter(Color.parseColor("#F5F7FA")); setOnClickListener { dialog.dismiss() }
        })
        topBar.addView(TextView(activity).apply {
            text = "History"; textSize = 19f; setTextColor(Color.parseColor("#F5F7FA"))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        val searchBox = EditText(activity).apply {
            hint = "Search history..."; visibility = View.GONE
            setBackgroundResource(R.drawable.bg_glass_pill)
            setTextColor(Color.parseColor("#F5F7FA")); setHintTextColor(Color.parseColor("#9AA5B8"))
            setPadding(40, 22, 40, 22)
        }
        topBar.addView(ImageButton(activity).apply {
            setBackgroundColor(Color.TRANSPARENT); setImageResource(android.R.drawable.ic_menu_search)
            setColorFilter(Color.parseColor("#F5F7FA"))
            setOnClickListener { searchBox.visibility = if (searchBox.visibility == View.VISIBLE) View.GONE else View.VISIBLE }
        })

        val contentFrame = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }
        val recycler = RecyclerView(activity).apply { layoutManager = LinearLayoutManager(activity) }
        val emptyView = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER
            layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT, Gravity.CENTER)
            addView(ImageView(activity).apply { setImageResource(R.drawable.ic_empty_history_clock) })
            addView(TextView(activity).apply {
                text = "No history"; textSize = 18f; setTextColor(Color.parseColor("#F5F7FA")); setPadding(0, 24, 0, 8)
            })
            addView(TextView(activity).apply {
                text = "Browsing history will appear here"; textSize = 13f; setTextColor(Color.parseColor("#9AA5B8"))
            })
        }
        contentFrame.addView(recycler); contentFrame.addView(emptyView)

        val bottomBar = LinearLayout(activity).apply {
            orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER
            setBackgroundResource(R.drawable.bg_glass_bottom_bar); setPadding(24, 24, 24, 24)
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
        bottomBar.addView(btnSites); bottomBar.addView(View(activity).apply { layoutParams = LinearLayout.LayoutParams(24, 1) }); bottomBar.addView(btnVideos)

        fun reload(query: String = "") {
            btnSites.setBackgroundResource(if (!showingVideos) R.drawable.bg_pill_cyan_active else 0)
            btnVideos.setBackgroundResource(if (showingVideos) R.drawable.bg_pill_cyan_active else 0)
            val items = activity.storage.getHistory(showingVideos)
                .filter { query.isBlank() || it.title.contains(query, true) || it.url.contains(query, true) }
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
                        onDelete = {
                            val remaining = activity.storage.getHistory(showingVideos).filterNot { it.id == entry.id }
                            activity.storage.clearHistory(showingVideos)
                            remaining.asReversed().forEach { activity.storage.addHistory(it) }
                            reload(searchBox.text.toString())
                        }
                    ))
                }
            }
        }
        btnSites.setOnClickListener { showingVideos = false; reload(searchBox.text.toString()) }
        btnVideos.setOnClickListener { showingVideos = true; reload(searchBox.text.toString()) }
        searchBox.addTextChangedListener(object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) { reload(s?.toString() ?: "") }
            override fun afterTextChanged(s: Editable?) {}
        })

        root.addView(topBar); root.addView(searchBox); root.addView(contentFrame); root.addView(bottomBar)
        reload()
        dialog.setContentView(root)
        dialog.show()
    }

    // 4. Dedicated Full-Screen Bookmarks Page
    fun showBookmarksDialog(activity: MainActivity) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL; setBackgroundColor(Color.parseColor("#141720"))
        }
        val contentFrame = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }
        val recycler = RecyclerView(activity).apply { layoutManager = LinearLayoutManager(activity) }
        val emptyView = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER
            layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT, Gravity.CENTER)
            addView(TextView(activity).apply { text = "No bookmarks yet"; textSize = 17f; setTextColor(Color.parseColor("#9AA5B8")) })
        }
        contentFrame.addView(recycler); contentFrame.addView(emptyView)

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
            text = "Bookmarks"; textSize = 19f; setTextColor(Color.parseColor("#F5F7FA"))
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

        root.addView(topBar); root.addView(contentFrame)
        reload()
        dialog.setContentView(root)
        dialog.show()
    }

    // 5. Dedicated Full-Screen Downloads Page
    fun showDownloadsDialog(activity: MainActivity) {
        val dialog = Dialog(activity, android.R.style.Theme_Black_NoTitleBar_Fullscreen)
        val root = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL; setBackgroundColor(Color.parseColor("#141720"))
        }
        val contentFrame = FrameLayout(activity).apply {
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        }
        val recycler = RecyclerView(activity).apply { layoutManager = LinearLayoutManager(activity) }
        val emptyView = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER
            layoutParams = FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT, Gravity.CENTER)
            addView(TextView(activity).apply { text = "No downloads yet"; textSize = 17f; setTextColor(Color.parseColor("#9AA5B8")) })
        }
        contentFrame.addView(recycler); contentFrame.addView(emptyView)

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
            text = "Downloads"; textSize = 19f; setTextColor(Color.parseColor("#F5F7FA"))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply { marginStart = 24 }
        })
        topBar.addView(TextView(activity).apply {
            text = "Clear"; textSize = 13f; setTypeface(null, Typeface.BOLD)
            setTextColor(Color.parseColor("#EF5350")); setPadding(20, 12, 20, 12)
            setOnClickListener { localItems.clear(); reload(); Toast.makeText(activity, "Downloads cleared", Toast.LENGTH_SHORT).show() }
        })

        root.addView(topBar); root.addView(contentFrame)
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
    print(f"\nDone! Applied all 5 polish patches ({len(PATCHES)} files updated).")


if __name__ == "__main__":
    main()
