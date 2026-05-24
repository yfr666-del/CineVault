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
