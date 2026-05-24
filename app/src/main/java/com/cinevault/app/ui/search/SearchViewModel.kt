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
