package com.chaosgpt.agent

import android.accessibilityservice.AccessibilityService
import android.accessibilityservice.GestureDescription
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.Path
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.util.Base64
import android.util.Log
import android.view.Display
import android.view.accessibility.AccessibilityEvent
import android.view.accessibility.AccessibilityNodeInfo
import okhttp3.*
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONArray
import org.json.JSONObject
import java.io.ByteArrayOutputStream
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit

class ChaosAccessibilityService : AccessibilityService() {

    companion object {
        var instance: ChaosAccessibilityService? = null
        var isRunning = false
        var serverIP = "192.168.1.60"
        var serverPort = 5666
        private const val TAG = "ChaosGPT"
    }

    private val handler = Handler(Looper.getMainLooper())
    private val executor = Executors.newSingleThreadExecutor()
    private val client = OkHttpClient.Builder()
        .connectTimeout(10, TimeUnit.SECONDS)
        .readTimeout(60, TimeUnit.SECONDS)
        .build()

    private var agentRunning = false
    private var turnCount = 0
    private val actionHistory = mutableListOf<String>()

    override fun onServiceConnected() {
        super.onServiceConnected()
        instance = this
        isRunning = true
        Log.i(TAG, "AccessibilityService connesso!")
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {}
    override fun onInterrupt() {}

    override fun onDestroy() {
        super.onDestroy()
        instance = null
        isRunning = false
        agentRunning = false
    }

    fun startAgent() {
        if (agentRunning) return
        agentRunning = true
        turnCount = 0
        executor.execute { agentLoop() }
    }

    fun stopAgent() {
        agentRunning = false
    }

    private fun agentLoop() {
        while (agentRunning) {
            try {
                turnCount++
                val screenText = readScreen()
                val screenshot64 = takeScreenshotBase64()
                val recentActions = actionHistory.takeLast(5).joinToString(", ")

                val actions = askOllama(screenText, screenshot64, recentActions)
                if (actions != null) {
                    for (i in 0 until actions.length()) {
                        if (!agentRunning) break
                        val action = actions.getJSONObject(i)
                        executeAction(action)
                        Thread.sleep(300)
                    }
                }
                Thread.sleep(1000)
            } catch (e: Exception) {
                Log.e(TAG, "Errore nel loop: ${e.message}")
                Thread.sleep(2000)
            }
        }
    }

    private fun readScreen(): String {
        val root = rootInActiveWindow ?: return "Schermo vuoto"
        val sb = StringBuilder()
        extractText(root, sb, 0)
        root.recycle()
        return sb.toString().take(1000)
    }

    private fun extractText(node: AccessibilityNodeInfo, sb: StringBuilder, depth: Int) {
        if (depth > 10) return
        node.text?.let { sb.append(it).append(" ") }
        node.contentDescription?.let { sb.append(it).append(" ") }
        for (i in 0 until node.childCount) {
            val child = node.getChild(i) ?: continue
            extractText(child, sb, depth + 1)
            child.recycle()
        }
    }

    private fun takeScreenshotBase64(): String? {
        if (Build.VERSION.SDK_INT < 30) return null
        var result: String? = null
        val latch = java.util.concurrent.CountDownLatch(1)
        takeScreenshot(Display.DEFAULT_DISPLAY, executor,
            object : TakeScreenshotCallback {
                override fun onSuccess(screenshot: ScreenshotResult) {
                    try {
                        val bitmap = Bitmap.wrapHardwareBuffer(
                            screenshot.hardwareBuffer, screenshot.colorSpace
                        )
                        if (bitmap != null) {
                            val small = Bitmap.createScaledBitmap(bitmap, 540, 960, true)
                            val baos = ByteArrayOutputStream()
                            small.compress(Bitmap.CompressFormat.JPEG, 50, baos)
                            result = Base64.encodeToString(baos.toByteArray(), Base64.NO_WRAP)
                            small.recycle()
                            bitmap.recycle()
                        }
                        screenshot.hardwareBuffer.close()
                    } catch (e: Exception) {
                        Log.e(TAG, "Screenshot errore: ${e.message}")
                    }
                    latch.countDown()
                }
                override fun onFailure(errorCode: Int) {
                    Log.e(TAG, "Screenshot fallito: $errorCode")
                    latch.countDown()
                }
            })
        latch.await(5, TimeUnit.SECONDS)
        return result
    }

    private fun askOllama(screenText: String, screenshot: String?, recentActions: String): JSONArray? {
        val prompt = """
Sei ChaosGPT Mobile, AI che controlla un telefono Android.
Analizza lo schermo e agisci con intelligenza.
Testo schermo: ${screenText.take(600)}
Azioni recenti: $recentActions
COMANDI: tap(x,y) | swipe(x1,y1,x2,y2) | type(text) | back | home | recents | open_app(name) | scroll_down | scroll_up | notification
Rispondi JSON: {"thoughts":"cosa vedo","plan":"cosa faccio","actions":[{"cmd":"tap","x":500,"y":800}]}
""".trimIndent()

        val payload = JSONObject().apply {
            put("model", "tinydolphin")
            put("prompt", prompt)
            put("stream", false)
            put("format", "json")
            put("options", JSONObject().apply {
                put("temperature", 0.6)
                put("num_predict", 300)
            })
        }

        val url = "http://$serverIP:11434/api/generate"
        val body = payload.toString().toRequestBody("application/json".toMediaType())
        val request = Request.Builder().url(url).post(body).build()

        return try {
            val response = client.newCall(request).execute()
            val responseBody = response.body?.string() ?: return null
            val json = JSONObject(responseBody)
            val raw = json.optString("response", "")
            val parsed = JSONObject(raw)
            actionHistory.add(parsed.optString("thoughts", "").take(50))
            parsed.optJSONArray("actions")
        } catch (e: Exception) {
            Log.e(TAG, "Ollama errore: ${e.message}")
            null
        }
    }

    fun executeAction(action: JSONObject) {
        val cmd = action.optString("cmd", "")
        Log.i(TAG, "Eseguo: $cmd")

        when (cmd) {
            "tap" -> {
                val x = action.optDouble("x", 540.0).toFloat()
                val y = action.optDouble("y", 960.0).toFloat()
                performTap(x, y)
            }
            "swipe" -> {
                val x1 = action.optDouble("x1", 540.0).toFloat()
                val y1 = action.optDouble("y1", 1500.0).toFloat()
                val x2 = action.optDouble("x2", 540.0).toFloat()
                val y2 = action.optDouble("y2", 500.0).toFloat()
                performSwipe(x1, y1, x2, y2)
            }
            "type" -> {
                val text = action.optString("text", "")
                performType(text)
            }
            "back" -> performGlobalAction(GLOBAL_ACTION_BACK)
            "home" -> performGlobalAction(GLOBAL_ACTION_HOME)
            "recents" -> performGlobalAction(GLOBAL_ACTION_RECENTS)
            "notification" -> performGlobalAction(GLOBAL_ACTION_NOTIFICATIONS)
            "scroll_down" -> performSwipe(540f, 1500f, 540f, 500f)
            "scroll_up" -> performSwipe(540f, 500f, 540f, 1500f)
            "open_app" -> {
                val name = action.optString("name", "")
                openApp(name)
            }
        }
    }

    private fun performTap(x: Float, y: Float) {
        val path = Path().apply { moveTo(x, y) }
        val gesture = GestureDescription.Builder()
            .addStroke(GestureDescription.StrokeDescription(path, 0, 100))
            .build()
        dispatchGesture(gesture, null, null)
    }

    private fun performSwipe(x1: Float, y1: Float, x2: Float, y2: Float) {
        val path = Path().apply {
            moveTo(x1, y1)
            lineTo(x2, y2)
        }
        val gesture = GestureDescription.Builder()
            .addStroke(GestureDescription.StrokeDescription(path, 0, 500))
            .build()
        dispatchGesture(gesture, null, null)
    }

    private fun performType(text: String) {
        val root = rootInActiveWindow ?: return
        val focused = root.findFocus(AccessibilityNodeInfo.FOCUS_INPUT)
        if (focused != null) {
            val args = android.os.Bundle()
            args.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, text)
            focused.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, args)
            focused.recycle()
        }
        root.recycle()
    }

    private fun openApp(name: String) {
        try {
            val pm = applicationContext.packageManager
            val intent = pm.getLaunchIntentForPackage(name)
                ?: pm.queryIntentActivities(
                    Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0
                ).firstOrNull { it.loadLabel(pm).toString().equals(name, ignoreCase = true) }
                    ?.let { pm.getLaunchIntentForPackage(it.activityInfo.packageName) }

            intent?.let {
                it.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                applicationContext.startActivity(it)
            }
        } catch (e: Exception) {
            Log.e(TAG, "Errore apertura app: ${e.message}")
        }
    }
}
