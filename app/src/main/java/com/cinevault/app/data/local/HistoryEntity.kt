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
