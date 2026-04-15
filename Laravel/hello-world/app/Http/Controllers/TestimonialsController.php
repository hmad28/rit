<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class TestimonialsController extends Controller
{
    public function data()
    {
        $row = ['Mr. John', 'Ms. Lilia'];
        return view('testimonials.data', compact('row'));
    }
}
