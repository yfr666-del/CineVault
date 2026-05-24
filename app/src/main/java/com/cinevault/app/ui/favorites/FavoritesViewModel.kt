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
