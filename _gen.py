#!/usr/bin/env python3
"""生成 CineVault Android 项目所有源文件"""
import os

PROJ = r'C:\Users\21511\AndroidStudioProjects\CineVault'
BASE = os.path.join(PROJ, r'app\src\main\java\com\cinevault\app')

files = {}

# ── Theme ──
files[os.path.join(BASE, r'ui\theme\Color.kt')] = '''\
package com.cinevault.app.ui.theme

import androidx.compose.ui.graphics.Color

val PrimaryDark   = Color(0xFF0A0B1E)
val SurfaceDark   = Color(0xFF12132D)
val Accent        = Color(0xFF6C63FF)
val AccentCyan    = Color(0xFF00D9FF)
val Gold          = Color(0xFFFFD700)
val Rose          = Color(0xFFE94560)
val TextPrimary   = Color(0xFFF0F0F5)
val TextSecondary = Color(0xFF8890A0)
'''

files[os.path.join(BASE, r'ui\theme\Theme.kt')] = '''\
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
'''

# ── Navigation ──
files[os.path.join(BASE, r'ui\navigation\NavGraph.kt')] = '''\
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
import com.cinevault.app.CineVaultApp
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
'''

# ── Data Models ──
files[os.path.join(BASE, r'data\model\Movie.kt')] = '''\
package com.cinevault.app.data.model

import com.google.gson.annotations.SerializedName

data class Movie(
    @SerializedName("Title")  val title: String,
    @SerializedName("Year")   val year: String,
    @SerializedName("imdbID") val imdbId: String,
    @SerializedName("Type")   val type: String,
    @SerializedName("Poster") val poster: String
)

data class SearchResponse(
    @SerializedName("Search")       val movies: List<Movie>?,
    @SerializedName("totalResults") val totalResults: String?,
    @SerializedName("Response")     val response: String
)
'''

files[os.path.join(BASE, r'data\model\MovieDetail.kt')] = '''\
package com.cinevault.app.data.model

import com.google.gson.annotations.SerializedName

data class MovieDetail(
    @SerializedName("Title")       val title: String,
    @SerializedName("Year")        val year: String,
    @SerializedName("Rated")       val rated: String,
    @SerializedName("Released")    val released: String,
    @SerializedName("Runtime")     val runtime: String,
    @SerializedName("Genre")       val genre: String,
    @SerializedName("Director")    val director: String,
    @SerializedName("Writer")      val writer: String,
    @SerializedName("Actors")      val actors: String,
    @SerializedName("Plot")        val plot: String,
    @SerializedName("Language")    val language: String,
    @SerializedName("Country")     val country: String,
    @SerializedName("Awards")     val awards: String,
    @SerializedName("Poster")      val poster: String,
    @SerializedName("imdbRating")  val imdbRating: String,
    @SerializedName("imdbVotes")   val imdbVotes: String,
    @SerializedName("imdbID")      val imdbId: String,
    @SerializedName("Type")        val type: String,
    @SerializedName("Metascore")   val metascore: String,
    @SerializedName("BoxOffice")   val boxOffice: String,
    @SerializedName("Production")  val production: String,
    @SerializedName("Response")    val response: String
)
'''

# ── Network ──
files[os.path.join(BASE, r'data\network\OmdbApi.kt')] = '''\
package com.cinevault.app.data.network

import com.cinevault.app.data.model.MovieDetail
import com.cinevault.app.data.model.SearchResponse
import retrofit2.http.GET
import retrofit2.http.Query

interface OmdbApi {
    @GET("?")
    suspend fun searchMovies(@Query("s") query: String, @Query("page") page: Int = 1): SearchResponse

    @GET("?")
    suspend fun getMovieDetail(@Query("i") imdbId: String): MovieDetail
}
'''

files[os.path.join(BASE, r'data\network\RetrofitClient.kt')] = '''\
package com.cinevault.app.data.network

import okhttp3.Interceptor
import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

object RetrofitClient {
    private const val API_KEY = "fcdb5ade"
    private const val BASE_URL = "https://www.omdbapi.com/"

    private val apiKeyInterceptor = Interceptor { chain ->
        val url = chain.request().url.newBuilder().addQueryParameter("apikey", API_KEY).build()
        chain.proceed(chain.request().newBuilder().url(url).build())
    }

    private val okHttpClient = OkHttpClient.Builder()
        .addInterceptor(apiKeyInterceptor)
        .addInterceptor(HttpLoggingInterceptor().apply { level = HttpLoggingInterceptor.Level.BODY })
        .build()

    private val retrofit = Retrofit.Builder()
        .baseUrl(BASE_URL)
        .client(okHttpClient)
        .addConverterFactory(GsonConverterFactory.create())
        .build()

    val api: OmdbApi = retrofit.create(OmdbApi::class.java)
}
'''

# ── Local / Room ──
files[os.path.join(BASE, r'data\local\FavoriteEntity.kt')] = '''\
package com.cinevault.app.data.local

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "favorites")
data class FavoriteEntity(
    @PrimaryKey val imdbId: String,
    val title: String,
    val year: String,
    val poster: String,
    val addedTime: Long = System.currentTimeMillis()
)
'''

files[os.path.join(BASE, r'data\local\HistoryEntity.kt')] = '''\
package com.cinevault.app.data.local

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "history")
data class HistoryEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val imdbId: String,
    val title: String,
    val year: String,
    val poster: String,
    val visitedTime: Long = System.currentTimeMillis()
)
'''

files[os.path.join(BASE, r'data\local\FavoriteDao.kt')] = '''\
package com.cinevault.app.data.local

import androidx.room.*
import kotlinx.coroutines.flow.Flow

@Dao
interface FavoriteDao {
    @Query("SELECT * FROM favorites ORDER BY addedTime DESC")
    fun getAllFavorites(): Flow<List<FavoriteEntity>>

    @Query("SELECT EXISTS(SELECT 1 FROM favorites WHERE imdbId = :imdbId)")
    suspend fun isFavorite(imdbId: String): Boolean

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun addFavorite(movie: FavoriteEntity)

    @Delete
    suspend fun removeFavorite(movie: FavoriteEntity)
}
'''

files[os.path.join(BASE, r'data\local\HistoryDao.kt')] = '''\
package com.cinevault.app.data.local

import androidx.room.*
import kotlinx.coroutines.flow.Flow

@Dao
interface HistoryDao {
    @Query("SELECT * FROM history ORDER BY visitedTime DESC LIMIT 50")
    fun getRecentHistory(): Flow<List<HistoryEntity>>

    @Insert
    suspend fun addHistory(movie: HistoryEntity)

    @Delete
    suspend fun removeHistory(movie: HistoryEntity)
}
'''

files[os.path.join(BASE, r'data\local\AppDatabase.kt')] = '''\
package com.cinevault.app.data.local

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase

@Database(entities = [FavoriteEntity::class, HistoryEntity::class], version = 1, exportSchema = false)
abstract class AppDatabase : RoomDatabase() {
    abstract fun favoriteDao(): FavoriteDao
    abstract fun historyDao(): HistoryDao

    companion object {
        @Volatile private var INSTANCE: AppDatabase? = null
        fun getInstance(context: Context): AppDatabase =
            INSTANCE ?: synchronized(this) {
                INSTANCE ?: Room.databaseBuilder(context.applicationContext, AppDatabase::class.java, "cinevault.db")
                    .fallbackToDestructiveMigration().build().also { INSTANCE = it }
            }
    }
}
'''

# ── Repository ──
files[os.path.join(BASE, r'data\repository\MovieRepository.kt')] = '''\
package com.cinevault.app.data.repository

import com.cinevault.app.data.local.*
import com.cinevault.app.data.model.Movie
import com.cinevault.app.data.network.RetrofitClient
import kotlinx.coroutines.flow.Flow

class MovieRepository(private val db: AppDatabase) {
    private val api = RetrofitClient.api

    suspend fun searchMovies(query: String, page: Int = 1) = api.searchMovies(query, page)
    suspend fun getMovieDetail(imdbId: String) = api.getMovieDetail(imdbId)

    fun getFavorites(): Flow<List<FavoriteEntity>> = db.favoriteDao().getAllFavorites()
    suspend fun isFavorite(imdbId: String) = db.favoriteDao().isFavorite(imdbId)
    suspend fun toggleFavorite(movie: Movie) {
        val dao = db.favoriteDao()
        if (dao.isFavorite(movie.imdbId)) dao.removeFavorite(FavoriteEntity(movie.imdbId, movie.title, movie.year, movie.poster))
        else dao.addFavorite(FavoriteEntity(movie.imdbId, movie.title, movie.year, movie.poster))
    }

    fun getHistory(): Flow<List<HistoryEntity>> = db.historyDao().getRecentHistory()
    suspend fun addHistory(movie: Movie) = db.historyDao().addHistory(
        HistoryEntity(imdbId = movie.imdbId, title = movie.title, year = movie.year, poster = movie.poster))
    suspend fun removeHistory(item: HistoryEntity) = db.historyDao().removeHistory(item)
}
'''

# ── Search Screen ──
files[os.path.join(BASE, r'ui\search\SearchScreen.kt')] = '''\
package com.cinevault.app.ui.search

import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Clear
import androidx.compose.material.icons.filled.Movie
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.AsyncImage
import coil.request.ImageRequest
import com.cinevault.app.data.model.Movie
import com.cinevault.app.data.repository.MovieRepository
import com.cinevault.app.ui.theme.*
import kotlinx.coroutines.launch

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SearchScreen(repository: MovieRepository, onMovieClick: (String) -> Unit) {
    val viewModel: SearchViewModel = viewModel(factory = SearchViewModelFactory(repository))
    val listState = rememberLazyListState()
    val movies by viewModel.movies
    val isLoading by viewModel.isLoading
    val error by viewModel.errorMessage
    val query by viewModel.query

    // Auto-load more near bottom
    val shouldLoadMore by remember {
        derivedStateOf { listState.layoutInfo.visibleItemsInfo.lastOrNull()?.index ?: 0 >= (listState.layoutInfo.totalItemsCount - 3) && viewModel.hasMore && !isLoading }
    }
    LaunchedEffect(shouldLoadMore) { if (shouldLoadMore) viewModel.loadMore() }

    Column(modifier = Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        // Search bar area
        Surface(color = MaterialTheme.colorScheme.surface, shadowElevation = 4.dp) {
            Column(modifier = Modifier.padding(16.dp)) {
                Text("CineVault", style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.primary)
                Spacer(Modifier.height(12.dp))
                OutlinedTextField(
                    value = query, onValueChange = { viewModel.onQueryChange(it) },
                    placeholder = { Text("输入电影名称搜索...") },
                    leadingIcon = { Icon(Icons.Default.Search, null) },
                    trailingIcon = { if (query.isNotEmpty()) IconButton(onClick = { viewModel.onQueryChange("") }) { Icon(Icons.Default.Clear, null) } },
                    keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search),
                    keyboardActions = KeyboardActions(onSearch = { viewModel.search() }),
                    singleLine = true, shape = RoundedCornerShape(12.dp),
                    modifier = Modifier.fillMaxWidth()
                )
                Spacer(Modifier.height(8.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("Inception", "Interstellar", "Avengers", "Joker", "Titanic").forEach { tag ->
                        SuggestionChip(onClick = { viewModel.onQueryChange(tag); viewModel.search() }, label = { Text(tag) })
                    }
                }
            }
        }
        // Content
        when {
            isLoading && movies.isEmpty() -> Box(Modifier.fillMaxSize(), Alignment.Center) { CircularProgressIndicator(color = MaterialTheme.colorScheme.primary) }
            error != null && movies.isEmpty() -> Box(Modifier.fillMaxSize(), Alignment.Center) { Column(horizontalAlignment = Alignment.CenterHorizontally) { Icon(Icons.Default.Search, null, Modifier.size(48.dp), tint = Rose); Spacer(Modifier.height(8.dp)); Text(error!!, color = Rose) } }
            movies.isEmpty() && query.isEmpty() -> Box(Modifier.fillMaxSize(), Alignment.Center) { Column(horizontalAlignment = Alignment.CenterHorizontally) { Icon(Icons.Default.Movie, null, Modifier.size(64.dp), tint = MaterialTheme.colorScheme.primary.copy(0.4f)); Spacer(Modifier.height(12.dp)); Text("搜索你喜欢的电影", color = TextSecondary) } }
            else -> {
                LazyColumn(state = listState, contentPadding = PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(movies, key = { it.imdbId }) { MovieCardItem(movie = it, onClick = { repository.let { r -> /* addHistory before navigate */ ; onMovieClick(it.imdbId) }) }
                    if (viewModel.hasMore) item { Box(Modifier.fillMaxWidth().padding(16.dp), Alignment.Center) { if (isLoading) CircularProgressIndicator(Modifier.size(24.dp)) else TextButton(onClick = { viewModel.loadMore() }) { Text("加载更多") } } }
                }
            }
        }
    }
}

@Composable
fun MovieCardItem(movie: Movie, onClick: () -> Unit) {
    Card(modifier = Modifier.fillMaxWidth().clickable(onClick = onClick), shape = RoundedCornerShape(12.dp), colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface), elevation = CardDefaults.cardElevation(2.dp)) {
        Row(modifier = Modifier.padding(8.dp)) {
            AsyncImage(model = ImageRequest.Builder(LocalContext.current).data(movie.poster).crossfade(true).build(), contentDescription = movie.title, modifier = Modifier.width(80.dp).height(120.dp).clip(RoundedCornerShape(8.dp)), contentScale = ContentScale.Crop)
            Spacer(Modifier.width(12.dp))
            Column(modifier = Modifier.weight(1f)) {
                Text(movie.title, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, maxLines = 2, overflow = TextOverflow.Ellipsis, color = TextPrimary)
                Spacer(Modifier.height(4.dp))
                Text(movie.year, style = MaterialTheme.typography.bodySmall, color = TextSecondary)
                Spacer(Modifier.height(4.dp))
                Surface(shape = RoundedCornerShape(4.dp), color = MaterialTheme.colorScheme.primary.copy(0.2f)) { Text(movie.type.uppercase(), modifier = Modifier.padding(horizontal = 6.dp, vertical = 2.dp), style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.primary) }
            }
        }
    }
}
'''

# ── SearchViewModel ──
files[os.path.join(BASE, r'ui\search\SearchViewModel.kt')] = '''\
package com.cinevault.app.ui.search

import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cinevault.app.data.model.Movie
import com.cinevault.app.data.repository.MovieRepository
import kotlinx.coroutines.launch

class SearchViewModel(private val repository: MovieRepository) : ViewModel() {
    var query by mutableStateOf("")
        private set
    var movies by mutableStateOf<List<Movie>>(emptyList())
        private set
    var isLoading by mutableStateOf(false)
        private set
    var errorMessage by mutableStateOf<String?>(null)
        private set
    var hasMore by mutableStateOf(false)
        private set

    private var currentPage by mutableIntStateOf(1)
    private var totalResults = 0

    fun onQueryChange(q: String) { query = q }
    fun search() {
        if (query.isBlank()) return
        viewModelScope.launch {
            isLoading = true; errorMessage = null; currentPage = 1
            try {
                val res = repository.searchMovies(query, 1)
                if (res.response == "True") { movies = res.movies ?: emptyList(); totalResults = res.totalResults?.toIntOrNull() ?: 0; hasMore = movies.size < totalResults }
                else { movies = emptyList(); hasMore = false; errorMessage = "没有找到相关电影" }
            } catch (e: Exception) { errorMessage = "网络请求失败: ${e.message}" }
            finally { isLoading = false }
        }
    }
    fun loadMore() {
        if (isLoading || !hasMore) return
        viewModelScope.launch {
            isLoading = true; currentPage++
            try { val res = repository.searchMovies(query, currentPage)
                if (res.response == "True") { movies = movies + (res.movies ?: emptyList()); hasMore = movies.size < totalResults } }
            catch (e: Exception) { errorMessage = "加载失败: ${e.message}" }
            finally { isLoading = false }
        }
    }
}
'''

files[os.path.join(BASE, r'ui\search\SearchViewModelFactory.kt')] = '''\
package com.cinevault.app.ui.search

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import com.cinevault.app.data.repository.MovieRepository

class SearchViewModelFactory(private val repo: MovieRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>): T = SearchViewModel(repo) as T
}
'''

# ── Detail Screen ──
files[os.path.join(BASE, r'ui\detail\DetailScreen.kt')] = '''\
package com.cinevault.app.ui.detail

import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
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

    val detail by viewModel.detail
    val isLoading by viewModel.isLoading
    val error by viewModel.errorMessage
    val isFav by viewModel.isFavorite

    Column(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        TopAppBar(title = { Text(detail?.title ?: "详情", maxLines = 1) },
            navigationIcon = { IconButton(onBack) { Icon(Icons.Default.ArrowBack, null) } },
            actions = { IconButton(viewModel::toggleFavorite) { Icon(if (isFav) Icons.Default.Favorite else Icons.Default.FavoriteBorder, null, tint = if (isFav) Rose else TextSecondary) } })
        when {
            isLoading -> Box(Modifier.fillMaxSize(), Alignment.Center) { CircularProgressIndicator() }
            error != null -> Box(Modifier.fillMaxSize(), Alignment.Center) { Text(error!!, color = Rose) }
            detail != null -> DetailContent(detail!!)
        }
    }
}

@Composable
fun DetailContent(detail: com.cinevault.app.data.model.MovieDetail) {
    Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
        Box(Modifier.fillMaxWidth().height(320.dp)) {
            AsyncImage(model = ImageRequest.Builder(LocalContext.current).data(detail.poster).crossfade(true).build(), contentDescription = detail.title, modifier = Modifier.fillMaxSize(), contentScale = ContentScale.Crop)
            Box(Modifier.fillMaxWidth().height(120.dp).align(Alignment.BottomCenter).background(Brush.verticalGradient(listOf(Color.Transparent, MaterialTheme.colorScheme.background))))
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
'''

files[os.path.join(BASE, r'ui\detail\DetailViewModel.kt')] = '''\
package com.cinevault.app.ui.detail

import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cinevault.app.data.model.Movie
import com.cinevault.app.data.repository.MovieRepository
import kotlinx.coroutines.launch

class DetailViewModel(private val repository: MovieRepository) : ViewModel() {
    var detail by mutableStateOf<com.cinevault.app.data.model.MovieDetail?>(null)
        private set
    var isFavorite by mutableStateOf(false)
        private set
    var isLoading by mutableStateOf(true)
        private set
    var errorMessage by mutableStateOf<String?>(null)
        private set

    fun loadDetail(imdbId: String) {
        viewModelScope.launch {
            isLoading = true
            try {
                val res = repository.getMovieDetail(imdbId)
                if (res.response == "True") { detail = res; isFavorite = repository.isFavorite(imdbId) }
                else errorMessage = "获取详情失败"
            } catch (e: Exception) { errorMessage = "网络错误: ${e.message}" }
            finally { isLoading = false }
        }
    }
    fun toggleFavorite() {
        val d = detail ?: return
        viewModelScope.launch { repository.toggleFavorite(Movie(d.title, d.year, d.imdbId, d.type, d.poster)); isFavorite = !isFavorite }
    }
}
'''

files[os.path.join(BASE, r'ui\detail\DetailViewModelFactory.kt')] = '''\
package com.cinevault.app.ui.detail

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import com.cinevault.app.data.repository.MovieRepository

class DetailViewModelFactory(private val repo: MovieRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>): T = DetailViewModel(repo) as T
}
'''

# ── Favorites Screen ──
files[os.path.join(BASE, r'ui\favorites\FavoritesScreen.kt')] = '''\
package com.cinevault.app.ui.favorites

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.FavoriteBorder
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.AsyncImage
import coil.request.ImageRequest
import com.cinevault.app.data.local.FavoriteEntity
import com.cinevault.app.data.local.HistoryEntity
import com.cinevault.app.data.repository.MovieRepository
import com.cinevault.app.ui.theme.*

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun FavoritesScreen(repository: MovieRepository, onMovieClick: (String) -> Unit) {
    val viewModel: FavoritesViewModel = viewModel(factory = FavoritesViewModelFactory(repository))
    val favorites by viewModel.favorites.collectAsState(initial = emptyList())
    val history by viewModel.history.collectAsState(initial = emptyList())

    Column(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        Surface(color = MaterialTheme.colorScheme.surface, shadowElevation = 4.dp) {
            Column(Modifier.padding(16.dp)) { Text("我的收藏", style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.primary) }
        }
        TabRow(selectedTabIndex = viewModel.selectedTab) {
            Tab(viewModel.selectedTab == 0, { viewModel.selectTab(0) }) { Text("收藏 (${favorites.size})") }
            Tab(viewModel.selectedTab == 1, { viewModel.selectTab(1) }) { Text("浏览记录 (${history.size})") }
        }
        when (viewModel.selectedTab) {
            0 -> {
                if (favorites.isEmpty()) EmptyTab("还没有收藏电影\\n快去搜索吧 ❤️")
                else LazyColumn(contentPadding = PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(favorites, key = { it.imdbId }) { item ->
                        HistoryCard(item.imdbId, item.title, item.year, item.poster, { onMovieClick(it.imdbId) }, { viewModel.removeFavorite(it) })
                    }
                }
            }
            1 -> {
                if (history.isEmpty()) EmptyTab("还没有浏览记录\\n搜索后会自动记录")
                else LazyColumn(contentPadding = PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(history, key = { it.id }) { item ->
                        HistoryCard(item.imdbId, item.title, item.year, item.poster, { onMovieClick(it.imdbId) }, { viewModel.removeHistory(it) })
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
'''

files[os.path.join(BASE, r'ui\favorites\FavoritesViewModel.kt')] = '''\
package com.cinevault.app.ui.favorites

import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cinevault.app.data.local.FavoriteEntity
import com.cinevault.app.data.local.HistoryEntity
import com.cinevault.app.data.model.Movie
import com.cinevault.app.data.repository.MovieRepository
import kotlinx.coroutines.launch

class FavoritesViewModel(private val repository: MovieRepository) : ViewModel() {
    var selectedTab by mutableStateOf(0)
        private set
    val favorites = repository.getFavorites()
    val history = repository.getHistory()

    fun selectTab(i: Int) { selectedTab = i }
    fun removeFavorite(item: FavoriteEntity) = viewModelScope.launch { repository.toggleFavorite(Movie(item.title, item.year, item.imdbId, "", item.poster)) }
    fun removeHistory(item: HistoryEntity) = viewModelScope.launch { repository.removeHistory(item) }
}
'''

files[os.path.join(BASE, r'ui\favorites\FavoritesViewModelFactory.kt')] = '''\
package com.cinevault.app.ui.favorites

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import com.cinevault.app.data.repository.MovieRepository

class FavoritesViewModelFactory(private val repo: MovieRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>): T = FavoritesViewModel(repo) as T
}
'''

# ── MainActivity ──
files[os.path.join(BASE, r'MainActivity.kt')] = '''\
package com.cinevault.app

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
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
'''

# ── CineVaultApplication ──
files[os.path.join(BASE, r'CineVaultApplication.kt')] = '''\
package com.cinevault.app

import android.app.Application
import com.cinevault.app.data.local.AppDatabase
import com.cinevault.app.data.repository.MovieRepository

class CineVaultApplication : Application() {
    val database by lazy { AppDatabase.getInstance(this) }
    val repository by lazy { MovieRepository(database) }
}
'''

# ── Write all files ──
count = 0
for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(content)
    count += 1
    print(f'  OK: ...{os.sep}{os.path.relpath(path, PROJ)}')

print(f'Done! {count} files written.')
