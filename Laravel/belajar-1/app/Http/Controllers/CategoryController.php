<?php

namespace App\Http\Controllers;

use App\Models\Category;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

class CategoryController extends Controller
{
    public function index()
    {
        $data = DB::table('categories')->paginate(10);
        return view('category.index', compact('data'));
    }
    public function show($id)
    {
        $data = DB::table('categories')->where('id', $id)->first();
        return view('category.show', compact('data'));
    }
    public function create()
    {
        return view('category.create');
    }
    public function store(Request $request)
    {
        $request->validate(['name' => 'required|max:20']);
        Category::create(['name' => $request->name]);
        return redirect()->route('categories.index')->with('success', 'the data has been created successfully');
    }
    public function edit(Category $category){
        return view('category.edit', compact('category'));
    }
    public function update(Request $request, Category $category){
        $request->validate(['name' => 'required']);
        $category->update(['name' => $request->name]);
        return redirect()->route('categories.index')->with('success', 'the data has been updated successfully');
    }
    public function destroy(Category $category)
    {
        $category->delete();
        return redirect()->route('categories.index')->with('success', 'the data (<strong>'. $category->name .'</strong>) has been deleted successfully');
    }
}
