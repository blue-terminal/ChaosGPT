package com.chaosgpt.agent

import android.app.*
import android.content.Intent
import android.graphics.Color
import android.graphics.PixelFormat
import android.os.Build
import android.os.IBinder
import android.view.*
import android.widget.FrameLayout
import android.widget.TextView
import androidx.core.app.NotificationCompat

class ChaosOverlayService : Service() {

    companion object {
        var instance: ChaosOverlayService? = null
        var statusText = "ChaosGPT Pronto"
    }

    private var windowManager: WindowManager? = null
    private var overlayView: View? = null
    private var statusView: TextView? = null

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onCreate() {
        super.onCreate()
        instance = this
        createNotificationChannel()
        startForeground(1, buildNotification())
        createOverlay()
    }

    override fun onDestroy() {
        super.onDestroy()
        instance = null
        overlayView?.let { windowManager?.removeView(it) }
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                "chaosgpt_channel", "ChaosGPT Agent",
                NotificationManager.IMPORTANCE_LOW
            )
            getSystemService(NotificationManager::class.java).createNotificationChannel(channel)
        }
    }

    private fun buildNotification(): Notification {
        val intent = Intent(this, MainActivity::class.java)
        val pi = PendingIntent.getActivity(this, 0, intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)

        return NotificationCompat.Builder(this, "chaosgpt_channel")
            .setContentTitle("ChaosGPT Attivo")
            .setContentText("Agente autonomo in esecuzione")
            .setSmallIcon(android.R.drawable.ic_menu_compass)
            .setContentIntent(pi)
            .setOngoing(true)
            .build()
    }

    private fun createOverlay() {
        windowManager = getSystemService(WINDOW_SERVICE) as WindowManager

        val params = WindowManager.LayoutParams(
            WindowManager.LayoutParams.MATCH_PARENT,
            120,
            WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or
                    WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL,
            PixelFormat.TRANSLUCENT
        ).apply {
            gravity = Gravity.TOP
        }

        val frame = FrameLayout(this).apply {
            setBackgroundColor(Color.argb(180, 20, 0, 0))
            setPadding(20, 8, 20, 8)
        }

        statusView = TextView(this).apply {
            text = "ChaosGPT Mobile - Pronto"
            setTextColor(Color.RED)
            textSize = 14f
        }

        frame.addView(statusView)
        overlayView = frame
        windowManager?.addView(frame, params)
    }

    fun updateStatus(text: String) {
        statusView?.post { statusView?.text = text }
    }
}
