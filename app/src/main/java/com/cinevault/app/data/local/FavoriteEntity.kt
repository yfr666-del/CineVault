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
