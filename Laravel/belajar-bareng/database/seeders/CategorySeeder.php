<?php

namespace Database\Seeders;

use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;


class CategorySeeder extends Seeder
{
    /**
     * Run the database seeds.
     */
    public function run(): void
    {
        DB::table('categories')->insert([
            ['name' => 'Electronics', 'quantity' => 100],
            ['name' => 'Books', 'quantity' => 200],
            ['name' => 'Clothing', 'quantity' => 150],
            ['name' => 'Home Appliances', 'quantity' => 80],
            ['name' => 'Sports Equipment', 'quantity' => 50],
        ]);

        
    }
}
