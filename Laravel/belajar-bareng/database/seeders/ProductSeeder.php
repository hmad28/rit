<?php

namespace Database\Seeders;

use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;

class ProductSeeder extends Seeder
{
    /**
     * Run the database seeds.
     */
    public function run(): void
    {
        DB::table('products')->insert([
            ['image'=>'insertpichere.jpg', 'name' => 'Produk 1', 'description' => 'Deskripsi Produk 1', 'price' => 10000],
            ['image'=>'logoaulia.png', 'name' => 'Produk 2', 'description' => 'Deskripsi Produk 2', 'price' => 20000],
            ['image'=>'insertpichere.jpg', 'name' => 'Produk 3', 'description' => 'Deskripsi Produk 3', 'price' => 30000],
            ['image'=>'logoaulia.png', 'name' => 'Produk 4', 'description' => 'Deskripsi Produk 4', 'price' => 40000],
            ['image'=>'insertpichere.jpg', 'name' => 'Produk 5', 'description' => 'Deskripsi Produk 5', 'price' => 50000],
        ]);

        // You can also create products with different attribute
    }
}
