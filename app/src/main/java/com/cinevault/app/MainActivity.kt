package com.cinevault.app

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.navigation.compose.rememberNavController
import com.cinevault.app.ui.navigation.NavGraph
import com.cinevault.app.ui.theme.CineVaultTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            CineVaultTheme {
                NavGraph(repository = (application as CineVaultApplication).repository, navController = rememberNavController())
            }
        }
    }
}
