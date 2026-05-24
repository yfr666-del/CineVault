package com.cinevault.app

import android.app.Application
import com.cinevault.app.data.local.AppDatabase
import com.cinevault.app.data.repository.MovieRepository

class CineVaultApplication : Application() {
    val database by lazy { AppDatabase.getInstance(this) }
    val repository by lazy { MovieRepository(database) }
}
