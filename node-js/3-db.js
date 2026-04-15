// memasukkan/import modul mysql2 untuk koneksi ke database MySQL
const mysql = require('mysql2');

// membuat koneksi ke database MySQL
const connection = mysql.createConnection({
    'host': 'localhost',
    'user': 'root', // ganti dengan username MySQL Anda
    'password': '', // ganti dengan password MySQL Anda
    'database': 'node', // ganti dengan nama database Anda
    'port': 3306 // ganti dengan port MySQL Anda jika berbeda
})

// mencoba untuk menghubungkan ke database MySQL
// jika koneksi gagal, akan menampilkan pesan error
connection.connect((error) => {
    if (error) {
        console.error('Error connecting to the database:', error.stack) // menampilkan pesan error jika koneksi gagal
        // menghentikan eksekusi program jika koneksi gagal
        return
    }
    // jika berhasil, tampilkan ID koneksi
    // ID koneksi ini bisa digunakan untuk debugging
    // atau untuk memastikan koneksi berhasil
    console.log(`Connected to the MySQL database! ID: ${connection.threadId}`)
})

// mengekspor koneksi agar bisa digunakan di file lain
module.exports = connection