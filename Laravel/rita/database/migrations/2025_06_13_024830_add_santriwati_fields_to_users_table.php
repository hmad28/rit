<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        Schema::table('users', function (Blueprint $table) {
            $table->string('nama_panggilan')->nullable();
            $table->string('tempat_lahir')->nullable();
            $table->date('tanggal_lahir')->nullable();
            $table->string('nik')->nullable();
            $table->unsignedTinyInteger('anak_ke')->nullable();
            $table->unsignedTinyInteger('jumlah_saudara')->nullable();
            $table->string('status_keluarga')->nullable();
            $table->text('alamat_lengkap')->nullable();
            $table->string('nomor_hp')->nullable();
            $table->string('golongan_darah')->nullable();
            $table->text('riwayat_penyakit')->nullable();
            $table->text('hobi_minat')->nullable();
        });
    }
    
    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::table('users', function (Blueprint $table) {
            $table->dropColumn([
                'nama_panggilan',
                'tempat_lahir',
                'tanggal_lahir',
                'nik',
                'anak_ke',
                'jumlah_saudara',
                'status_keluarga',
                'alamat_lengkap',
                'nomor_hp',
                'golongan_darah',
                'riwayat_penyakit',
                'hobi_minat',
            ]);
        });
    }
};
