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
