package com.cinevault.app.ui.detail

import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.AsyncImage
import coil.request.ImageRequest
import com.cinevault.app.data.repository.MovieRepository
import com.cinevault.app.ui.theme.*
import kotlinx.coroutines.launch

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun DetailScreen(imdbId: String, repository: MovieRepository, onBack: () -> Unit) {
    val viewModel: DetailViewModel = viewModel(factory = DetailViewModelFactory(repository))
    LaunchedEffect(imdbId) { viewModel.loadDetail(imdbId) }

    val detail = viewModel.detail
    val isLoading = viewModel.isLoading
    val error = viewModel.errorMessage
    val isFav = viewModel.isFavorite

    Column(Modifier.fillMaxSize()) {
        TopAppBar(title = { Text(detail?.title ?: "详情", maxLines = 1) },
            navigationIcon = { IconButton(onBack) { Icon(Icons.Default.ArrowBack, null) } },
            actions = { IconButton(viewModel::toggleFavorite) { Icon(if (isFav) Icons.Default.Favorite else Icons.Default.FavoriteBorder, null, tint = if (isFav) Rose else TextSecondary) } })
        val e = error
        val d = detail
        when {
            isLoading -> Box(Modifier.fillMaxSize(), Alignment.Center) { CircularProgressIndicator() }
            e != null -> Box(Modifier.fillMaxSize(), Alignment.Center) { Text(e, color = Rose) }
            d != null -> DetailContent(d)
        }
    }
}

@Composable
fun DetailContent(detail: com.cinevault.app.data.model.MovieDetail) {
    Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        Box(Modifier.fillMaxWidth().height(320.dp)) {
            AsyncImage(model = ImageRequest.Builder(LocalContext.current).data(detail.poster).crossfade(true).build(), contentDescription = detail.title, modifier = Modifier.fillMaxSize(), contentScale = ContentScale.Crop)
            Box(Modifier.fillMaxWidth().height(120.dp).align(Alignment.BottomCenter).background(Brush.verticalGradient(listOf(Color.Transparent, MaterialTheme.colorScheme.surface))))
        }
        Column(Modifier.padding(16.dp)) {
            Text(detail.title, style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.Bold)
            Spacer(Modifier.height(4.dp))
            Text("${detail.year} · ${detail.runtime} · ${detail.rated}", color = TextSecondary)
            Spacer(Modifier.height(16.dp))
            Row(Modifier.fillMaxWidth(), Arrangement.SpaceEvenly) {
                ScoreItem("IMDb", detail.imdbRating, Gold)
                ScoreItem("Metascore", detail.metascore, AccentCyan)
            }
            Spacer(Modifier.height(16.dp))
            Text("类型", fontWeight = FontWeight.SemiBold)
            Spacer(Modifier.height(6.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                detail.genre.split(", ").forEach { g -> Surface(shape = RoundedCornerShape(16.dp), color = Accent.copy(0.2f)) { Text(g, modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp), color = Accent) } }
            }
            Spacer(Modifier.height(16.dp))
            if (detail.director != "N/A") InfoRow("导演", detail.director)
            if (detail.actors != "N/A") InfoRow("演员", detail.actors)
            if (detail.plot != "N/A") { Spacer(Modifier.height(16.dp)); Text("剧情", fontWeight = FontWeight.SemiBold); Spacer(Modifier.height(6.dp)); Text(detail.plot, color = TextSecondary) }
        }
    }
}

@Composable fun ScoreItem(label: String, value: String, color: Color) {
    Column(horizontalAlignment = Alignment.CenterHorizontally) { Text(value, style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = color); Text(label, style = MaterialTheme.typography.labelSmall, color = TextSecondary) }
}
@Composable fun InfoRow(label: String, value: String) {
    Row(modifier = Modifier.padding(vertical = 4.dp)) { Text("$label: ", fontWeight = FontWeight.Medium); Text(value, color = TextSecondary) }
}
