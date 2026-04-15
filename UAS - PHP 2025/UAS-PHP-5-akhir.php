<?php

// soal ke-6

echo "<h1>soal ke-6</h1>";

require "require.php";
include "include.php";

echo "include: " . "<br>" . $include;

echo "<br>";
echo "<br>";

echo "require: " . "<br>" . $require;

echo "<br>";
echo "<br>";

// soal ke-7

echo "<h1>soal ke-7</h1>";

$angka_prima = [ 2, 3, 5, 7];
$angka = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

foreach($angka as $index => $value) {
    if ($angka[$index] == $angka_prima[$index]) {
        echo "angka prima: " . $angka[$index] . "<br>";
    } else {
        echo "bukan angka prima: " . $angka[$index] . "<br>";
    }
}

echo "<br>";
echo "<br>";

// soal ke-8

echo "<h1>soal ke-8</h1>";

$nilai_siswa = [90, 100, 70, 60, 85];

foreach($nilai_siswa as $index => $nilai) {
    if ($nilai == 100) {
        echo $nilai . ": A <br>";
    } elseif ($nilai >= 80) {
        echo $nilai . ": B <br>";
    } elseif ($nilai >= 70) {
        echo $nilai . ": C <br>";
    } elseif ($nilai >= 60) {
        echo $nilai . ": D <br>";
    }
}

echo "<br>";
echo "<br>";

// soal ke-9

echo "<h1>soal ke-9</h1>";

?>
<form method="get">
    <input type="text" placeholder="masukkan nama" name="nama">
    <button type="submit" name="submit">submit</button>
</form>
<?php

if(!isset($_GET['submit'])) {
    echo "Nama wajib diisi!";
} else {
    echo $_GET['nama'];
}