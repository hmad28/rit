<?php

namespace Database\Seeders;

use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;
use Faker\Factory as Faker;
use Illuminate\Support\Str;

class CategorySeeder extends Seeder
{
    /**
     * Run the database seeds.
     */
    public function run(): void
    {
        $dummy = Faker::create();

        foreach (range(1, 1000) as $value) {
            DB::table('categories')->insert([
                'name' => Str::ucfirst($dummy->unique()->word)
            ]);
        }
    }
}
