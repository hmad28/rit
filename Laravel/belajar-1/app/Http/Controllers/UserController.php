<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;
use Illuminate\Support\Facades\Hash;

class UserController extends Controller
{
    public function edit(){
        return view('user.edit', ['user'=>Auth::user()]);
    }
    public function update(Request $request){
        $request->validate([
            'name'=> 'required',
            'email'=> 'required',
            'password'=> 'required',
        ]);

        $user = Auth::user();

        $user->update([
            'name'=> $request->name,
            'email'=> $request->email,
            'password'=> Hash::make($request->password),
        ]);

        Auth::logout();

        return redirect()->route('login')->with('success', 'Profile has been updated succesfully... please log in again!');
    }
}
