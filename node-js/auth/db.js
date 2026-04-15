const mysql = require('mysql2')

const connection = mysql.createConnection({
    host: 'localhost',
    user: 'root',
    password: '',
    database: 'node',
    port: 3306
})

connection.connect((error) => {
    if (error) {
        console.error('koneksi error')
    }
    console.log('koneksi berhasil')
})

// agar connection bisa dipakai di file lain
module.exports = connection                                                                         