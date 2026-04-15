<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;
use App\Models\Category;

class KategoriController extends Controller
{
    public function search()
    {
        $data = DB::table('categories')->paginate(10);
        return view('kategori.search', compact('data'));
    }
    public function result(Request $request)
    {
        if ($request->isMethod('post')) {
            // $name = $request->input('name_of_category'); agar bisa dgn method get dan post
            $title = $request->input('name_of_category');
            // Select * from categories where name like '%title%'
            $data = DB::table('categories')->where('name', 'like', '%' . $title . '%')->get();
            return view('kategori.result', compact('data'));
        }

        return redirect()->route('daftar.kategori')->with('error', 'Invalid request method');
    }
}
