package com.cinevault.app.ui.favorites

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import com.cinevault.app.data.repository.MovieRepository

class FavoritesViewModelFactory(private val repo: MovieRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>): T = FavoritesViewModel(repo) as T
}
