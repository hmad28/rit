<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\AuthController;
use App\Http\Controllers\UserController;
use App\Http\Controllers\ProfileController;
use App\Http\Controllers\CategoryController;
use App\Http\Controllers\KategoriController;
use App\Http\Controllers\ProductController;

Route::get('/', function () {
    return view('welcome');
});

// Route::get('/whatsapp', [ProfileController::class, 'whatsapp']);
// Route::get('/categories', [CategoryController::class, 'index']);
// Route::get('/categories/:id', [CategoryController::class, 'show']);

Route::resource('/categories', CategoryController::class)->middleware('auth');

Route::get('/kategori', [KategoriController::class, 'search'])->name('daftar.kategori');
Route::post('pencarian/kategori', [KategoriController::class, 'result'])->name('result');

// route = penghubung antara URL dgn fungsi
// dgn menggunakan resource, route akan otomatis terhubung ke 7 function yaitu index, store, create, update, show, edit, destroy

// php artisan route:list digunakan untuk melihat function2

// ada GET, POST, PUT, DESTROY ini semua adalah method pengiriman data nya... GET untuk mengambil data, POST untuk menambah data, PUT untuk mengubah data, DESTROY untuk menghapus data


Route::get('/login', [AuthController::class, 'showLogin'])->name('login');
Route::post('/login', [AuthController::class, 'login']);
Route::post('/logout', [AuthController::class, 'logout'])->name('logout');

Route::get('/dashboard', function () {
    return view('dashboard.index');
})->middleware('auth')->name('dashboard');

Route::resource('users', UserController::class);

Route::resource('products', ProductController::class);