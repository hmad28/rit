<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class HomeController extends Controller
{
    /**
     * Show the application dashboard.
     *
     * @return \Illuminate\View\View
     */
    public function index()
    {
        $title = 'Home Page';
        $name = 'Hammad';
        $warna = [
            'merah' => 'red',
            'hijau' => 'green',
            'biru' => 'blue',
        ];
        return view('home', compact('title', 'name'));
    }
}
