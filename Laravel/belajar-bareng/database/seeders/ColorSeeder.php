<?php

namespace Database\Seeders;

use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;
use App\Models\Color;

class ColorSeeder extends Seeder
{
    /**
     * Run the database seeds.
     */
    public function run(): void
    {
        $data = ['blue', 'red', 'green', 'yellow', 'orange'];
        foreach ($data as $item) {
            Color::create([
                'title' => $item,
            ]);
        };
    }
}
