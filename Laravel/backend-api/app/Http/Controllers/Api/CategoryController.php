<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Models\Category;
use Illuminate\Http\Request;

class CategoryController extends Controller
{
    /**
     * Display a listing of the resource.
     */
    public function index()
    {
        // 200 = OK, request berhasil
        // response()->json() = untuk agar bisa dibaca oleh frontend
        return response()->json(Category::all(), 200);
    }

    /**
     * Store a newly created resource in storage.
     */
    public function store(Request $request)
    {
        $request->validate(['title'=>'required|max:20']);

        $category = Category::create(['title'=>$request->title]);

        // 201 = permintaan berhasil
        return response()->json($category, 201);
    }

    /**
     * Display the specified resource.
     */
    public function show(int $id)
    {
        $category = Category::find($id);
        if (!$category) return response()->json(['message'=>'Not Found'], 404);
        return response()->json($category, 200);
    }

    /**
     * Update the specified resource in storage.
     */
    public function update(Request $request, string $id)
    {
        //
    }

    /**
     * Remove the specified resource from storage.
     */
    public function destroy($id)
    {
        $category = Category::find($id);
        if(!$category) return response()->json(['message' => 'Not Found'], 404);
        $category->delete();
        return response()->json(['message' => 'the data successfully deleted']);
    }
}
    