package com.cinevault.app.ui.navigation

import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Favorite
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavHostController
import androidx.navigation.compose.*
import com.cinevault.app.data.repository.MovieRepository
import com.cinevault.app.ui.detail.DetailScreen
import com.cinevault.app.ui.favorites.FavoritesScreen
import com.cinevault.app.ui.search.SearchScreen

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun NavGraph(repository: MovieRepository, navController: NavHostController) {
    val navBackStackEntry by navController.currentBackStackEntryAsState()
    val currentRoute = navBackStackEntry?.destination?.route
    val showBottomBar = currentRoute in listOf("search", "favorites")

    Scaffold(
        bottomBar = {
            if (showBottomBar) {
                NavigationBar(containerColor = MaterialTheme.colorScheme.surface) {
                    NavigationBarItem(
                        selected = currentRoute == "search",
                        onClick = { navController.navigate("search") { popUpTo("search") { saveState = true }; launchSingleTop = true; restoreState = true } },
                        icon = { Icon(Icons.Default.Search, contentDescription = "搜索") },
                        label = { Text("搜索") }
                    )
                    NavigationBarItem(
                        selected = currentRoute == "favorites",
                        onClick = { navController.navigate("favorites") { popUpTo("search") { saveState = true }; launchSingleTop = true; restoreState = true } },
                        icon = { Icon(Icons.Default.Favorite, contentDescription = "收藏") },
                        label = { Text("收藏") }
                    )
                }
            }
        }
    ) { padding ->
        NavHost(navController = navController, startDestination = "search",
            modifier = Modifier.padding(padding)) {
            composable("search") {
                SearchScreen(repository = repository, onMovieClick = { navController.navigate("detail/$it") })
            }
            composable("favorites") {
                FavoritesScreen(repository = repository, onMovieClick = { navController.navigate("detail/$it") })
            }
            composable("detail/{imdbId}") { backStackEntry ->
                val imdbId = backStackEntry.arguments?.getString("imdbId") ?: ""
                DetailScreen(imdbId = imdbId, repository = repository, onBack = { navController.popBackStack() })
            }
        }
    }
}
