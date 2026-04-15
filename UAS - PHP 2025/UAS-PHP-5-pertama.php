<?php
session_start();

// Soal ke-1

echo "<h1>soal ke-1</h1>";

$nama = "Hammad";
$usia = 17;
$hobi = "ngoding";

echo "nama: " . $nama . ", usia: " . $usia . ", hobi: " . $hobi;

echo "<br>";
echo "<br>";

// pertama yg harus ia lakukan adalah membuat variabelnya, kemudian berikan isinya
// salah satu manfaat menggunakan variable adalah agar memudahkan kita untuk menggunakannya berkali2 dgn mudah

// Soal ke-2

echo "<h1>soal ke-2</h1>";

?>
<form method="post">
    <input type="text" placeholder="masukkan angka" name="angka1">
    <input type="text" placeholder="masukkan angka" name="angka2">
    <button type="submit" name="tambah">+</button>
    <button type="submit" name="kurang">-</button>
    <button type="submit" name="kali">*</button>
    <button type="submit" name="bagi">/</button>
</form>
<?php
if(isset($_POST['tambah'])) {
    echo ($_POST['angka1'] + $_POST['angka2']);
}
if(isset($_POST['kurang'])) {
    echo ($_POST['angka1'] - $_POST['angka2']);
}
if(isset($_POST['kali'])) {
    echo ($_POST['angka1'] * $_POST['angka2']);
}
if(isset($_POST['bagi'])) {
    echo ($_POST['angka1'] / $_POST['angka2']);
}

echo "<br>";
echo "<br>";

// soal ke-3

echo "<h1>soal ke-3</h1>";

?>
<!-- <form method="post">
    <input type="text" placeholder="masukkan nama" name="nama">
    <button type="submit" name="submit">submit</button>
</form> -->
<?php
// if(isset($_POST['submit'])) {
//     echo $_POST['nama'];
// }
// method get akan mengirimkan data ke server secara terang2an
// method post akan mengirimkan data ke server secara tersembunyi

echo "<br>";
echo "<br>";

// soal ke-4

echo "<h1>soal ke-4</h1>";

$products = [
    ["nama" => "laptop", "harga" => 1000000],
    ["nama" => "monitor", "harga" => 2000000],
    ["nama" => "macbook", "harga" => 3000000],
];

foreach($products as $index => $value) {
    echo "Nama Produk: " . $value['nama'] . " | " . "Harga: " . $value['harga'] . "<br>";
    }
    
echo $products[0]['nama'];

echo "<br>";
echo "<br>";

// soal ke-5

echo "<h1>soal ke-5</h1>";

?>
<form method="post">
    <input type="text" placeholder="masukkan nama" name="nama">
    <button type="submit" name="submit">submit</button>
</form>
<?php


if(isset($_POST['submit'])) {
    echo $_SESSION['submit'] = $_POST['nama'];
}

if(isset($_SESSION['submit'])) {
    echo 'berhasil';
} else {
    echo 'gagal';
}

echo "<br>";
echo "<br>";