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
