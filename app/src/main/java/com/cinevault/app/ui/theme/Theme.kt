package com.cinevault.app.ui.theme

import android.app.Activity
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalView
import androidx.core.view.WindowCompat

private val DarkColorScheme = darkColorScheme(
    primary = Accent, secondary = AccentCyan, tertiary = Gold,
    background = PrimaryDark, surface = SurfaceDark,
    onPrimary = TextPrimary, onBackground = TextPrimary, onSurface = TextPrimary,
    error = Rose
)

private val LightColorScheme = lightColorScheme(
    primary = Accent, secondary = AccentCyan, tertiary = Gold,
    background = androidx.compose.ui.graphics.Color(0xFFF5F5FA),
    surface = androidx.compose.ui.graphics.Color.White
)

@Composable
fun CineVaultTheme(darkTheme: Boolean = true, content: @Composable () -> Unit) {
    val colorScheme = if (darkTheme) DarkColorScheme else LightColorScheme
    val view = LocalView.current
    if (!view.isInEditMode) {
        val window = (view.context as Activity).window
        window.statusBarColor = colorScheme.background.toArgb()
        WindowCompat.getInsetsController(window, view).isAppearanceLightStatusBars = false
    }
    MaterialTheme(colorScheme = colorScheme, typography = Typography(), content = content)
}
