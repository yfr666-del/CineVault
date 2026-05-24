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
