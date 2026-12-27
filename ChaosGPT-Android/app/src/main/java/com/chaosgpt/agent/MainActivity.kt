package com.chaosgpt.agent

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.Settings
import android.widget.*
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {

    private lateinit var statusText: TextView
    private lateinit var logText: TextView
    private lateinit var ipInput: EditText
    private lateinit var startBtn: Button
    private lateinit var stopBtn: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        statusText = findViewById(R.id.statusText)
        logText = findViewById(R.id.logText)
        ipInput = findViewById(R.id.ipInput)
        startBtn = findViewById(R.id.startBtn)
        stopBtn = findViewById(R.id.stopBtn)

        ipInput.setText(ChaosAccessibilityService.serverIP)

        findViewById<Button>(R.id.accessibilityBtn).setOnClickListener {
            startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS))
        }

        findViewById<Button>(R.id.overlayBtn).setOnClickListener {
            if (!Settings.canDrawOverlays(this)) {
                startActivity(Intent(
                    Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                    Uri.parse("package:$packageName")
                ))
            } else {
                addLog("Permesso overlay gia` attivo")
            }
        }

        startBtn.setOnClickListener {
            val ip = ipInput.text.toString().trim()
            if (ip.isNotEmpty()) {
                ChaosAccessibilityService.serverIP = ip
            }

            if (!ChaosAccessibilityService.isRunning) {
                addLog("ERRORE: Attiva prima il servizio Accessibilita`!")
                statusText.text = "Attiva Accessibilita`!"
                return@setOnClickListener
            }

            if (Settings.canDrawOverlays(this)) {
                startService(Intent(this, ChaosOverlayService::class.java))
            }

            ChaosAccessibilityService.instance?.startAgent()
            statusText.text = "AGENTE ATTIVO"
            statusText.setTextColor(0xFFFF0000.toInt())
            addLog("ChaosGPT Mobile avviato! Server: $ip:11434")
        }

        stopBtn.setOnClickListener {
            ChaosAccessibilityService.instance?.stopAgent()
            stopService(Intent(this, ChaosOverlayService::class.java))
            statusText.text = "FERMATO"
            statusText.setTextColor(0xFF888888.toInt())
            addLog("ChaosGPT fermato")
        }

        updateStatus()
    }

    override fun onResume() {
        super.onResume()
        updateStatus()
    }

    private fun updateStatus() {
        if (ChaosAccessibilityService.isRunning) {
            statusText.text = "Accessibilita`: OK"
            statusText.setTextColor(0xFF00FF00.toInt())
        } else {
            statusText.text = "Attiva Accessibilita`!"
            statusText.setTextColor(0xFFFF4444.toInt())
        }
    }

    private fun addLog(msg: String) {
        val current = logText.text.toString()
        val lines = current.split("\n").takeLast(20)
        logText.text = (lines + msg).joinToString("\n")
        logText.parent?.let { (it as ScrollView).fullScroll(ScrollView.FOCUS_DOWN) }
    }
}
