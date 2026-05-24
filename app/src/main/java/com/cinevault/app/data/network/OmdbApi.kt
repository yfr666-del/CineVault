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
