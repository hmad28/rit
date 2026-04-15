<?php
// soal ke-1
// mencetak nama sendiri dgn php

echo "Hammad";
echo "<br>";
echo "<br>";

// soal ke-2
// buat variable, jelaskan dgn komen, cetak dgn multiple

$nama = "hammad";
// ini adalah variable, digunakan untuk menyimpan nilai

echo "halo " . $nama;
// mencetak dgn multiple
echo "<br>";
echo "<br>";

// soal ke-3
// implementasikan if, else if dan else... dalam studi kasus angka

$kelas = 7;

if ($kelas <= 6 && $kelas >= 1) {
    echo $kelas . " SD";
} elseif ($kelas <= 9 && $kelas >= 7) {
    echo $kelas . " SMP";
} else {
    echo $kelas . " SMA";
}

echo "<br>";
echo "<br>";

// soal ke-4
// implementasikan while, if, else if dan else... dalam studi kasus angka

$a = 0;
 
while ($a <= 12) {
    $a++;
    if ($a <= 6 && $a >= 1) {
        echo $a . " SD <br>";
    } elseif ($a <= 9 && $a >= 7) {
        echo $a . " SMP <br>";
    } else {
        echo $a . " SMA <br>";
        if ($a == 12) {
            break;
        }
    }
}


echo "<br>";

// soal ke-5
// cetak angka 100 kelipatan 10 hingga 200 dgn for

for ($i=100; $i < 201; $i+=10) { 
    echo " " . $i;
}

echo "<br>";
echo "<br>";

// soal ke-6
// buat array 1 dimensi yg isinya nama2 bulan, cetak bulan mei

$bulan = ["jan", "feb", "mar", "apr", "mei", "jun", "jul", "aug", "sep", "oct", "nov", "des"];

foreach ($bulan as $key => $value) {
    if ($value == "mei") {
        echo $value;
    }
}

echo "<br>";
echo "<br>";

// soal ke-7
// implementasikan cookie

$_COOKIE = "hammad";
echo $_COOKIE;

echo "<br>";
echo "<br>";

// soal ke-8
// implementasikan session

$_SESSION = "hammad";
echo $_SESSION;

echo "<br>";
echo "<br>";

// soal ke-9
// 

echo "<br>";