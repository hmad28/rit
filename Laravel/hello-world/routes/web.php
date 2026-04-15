<?php

use App\Http\Controllers\TestimonialsController;
use Illuminate\Support\Facades\Route;

Route::get('/', function () {
    return view('welcome');
});

Route::get('/blog/ijazah-palsu-saat-ini-lagi-trending', function () {
    return view('ijazah', ['judul' => 'presiden ijazah palsu']);
});

Route::get('/test-tailwind', function () {
    return view('tes-tailwind');
});

Route::get('/testimoni', [TestimonialsController::class, 'data'])->name('testimoni.pelanggan');
