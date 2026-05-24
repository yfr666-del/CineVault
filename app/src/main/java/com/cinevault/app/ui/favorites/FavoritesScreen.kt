package com.cinevault.app.ui.favorites

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.FavoriteBorder
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.AsyncImage
import coil.request.ImageRequest
import com.cinevault.app.data.repository.MovieRepository
import com.cinevault.app.ui.theme.*

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun FavoritesScreen(repository: MovieRepository, onMovieClick: (String) -> Unit) {
    val viewModel: FavoritesViewModel = viewModel(factory = FavoritesViewModelFactory(repository))
    val favorites by viewModel.favorites.collectAsState(initial = emptyList())
    val history by viewModel.history.collectAsState(initial = emptyList())

    Column(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.surface)) {
        Surface(color = MaterialTheme.colorScheme.surface, shadowElevation = 4.dp) {
            Column(Modifier.padding(16.dp)) { Text("我的收藏", style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.primary) }
        }
        TabRow(selectedTabIndex = viewModel.selectedTab) {
            Tab(viewModel.selectedTab == 0, { viewModel.selectTab(0) }) { Text("收藏 (${favorites.size})") }
            Tab(viewModel.selectedTab == 1, { viewModel.selectTab(1) }) { Text("浏览记录 (${history.size})") }
        }
        when (viewModel.selectedTab) {
            0 -> {
                if (favorites.isEmpty()) EmptyTab("还没有收藏电影\n快去搜索吧 ❤️")
                else LazyColumn(contentPadding = PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(favorites, key = { it.imdbId }) { item ->
                        HistoryCard(item.imdbId, item.title, item.year, item.poster, { onMovieClick(item.imdbId) }, { viewModel.removeFavorite(item) })
                    }
                }
            }
            1 -> {
                if (history.isEmpty()) EmptyTab("还没有浏览记录\n搜索后会自动记录")
                else LazyColumn(contentPadding = PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(history, key = { it.id }) { item ->
                        HistoryCard(item.imdbId, item.title, item.year, item.poster, { onMovieClick(item.imdbId) }, { viewModel.removeHistory(item) })
                    }
                }
            }
        }
    }
}

@Composable
fun HistoryCard(imdbId: String, title: String, year: String, poster: String, onClick: () -> Unit, onDelete: () -> Unit) {
    Card(modifier = Modifier.fillMaxWidth().clickable(onClick = onClick), shape = RoundedCornerShape(12.dp), colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
        Row(modifier = Modifier.padding(8.dp)) {
            AsyncImage(model = ImageRequest.Builder(LocalContext.current).data(poster).crossfade(true).build(), contentDescription = title, modifier = Modifier.width(60.dp).height(90.dp).clip(RoundedCornerShape(8.dp)), contentScale = ContentScale.Crop)
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) { Text(title, fontWeight = FontWeight.Bold, maxLines = 2, overflow = TextOverflow.Ellipsis); Spacer(Modifier.height(4.dp)); Text(year, color = TextSecondary) }
        }
    }
}

@Composable
fun EmptyTab(msg: String) {
    Box(Modifier.fillMaxSize(), Alignment.Center) { Column(horizontalAlignment = Alignment.CenterHorizontally) { Icon(Icons.Default.FavoriteBorder, null, Modifier.size(64.dp), tint = TextSecondary.copy(0.4f)); Spacer(Modifier.height(12.dp)); Text(msg, color = TextSecondary) } }
}
