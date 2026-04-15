// memanggil library http 
const http = require('http')

// memanggil file db.js
const connection = require('./3-db.js')
const { json } = require('stream/consumers')

// membuat server dgn method atau fungsi createServer()
const server = http.createServer((req, res) => {

    // cek url dan method
    if (req.url === '/api/categories' && req.method === 'GET') {
        connection.query("SELECT * FROM categories", (error, results) => {
          // respon setelah dibuatnya server
          if (error) {
            // 500 = status gagal
            // writeHead untuk status
            res.writeHead(500, {
              "Content-Type": "application/json",
            }); // untuk mengizinkan akses dari semua origin

            // mencetak output atau body atau result
            res.end(JSON.stringify({ error: "database query failed" }));
            return
          }
          // 200 = status kode oke success
          res.writeHead(200, {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "http://127.0.0.1:5500",
            "Access-Control-Allow-Methods": "GET",
          });
          // mencetak output atau body atau result
          res.end(JSON.stringify(results));
        });
    }
})

// membuat port di node js
// port defaultnya gk ada, 
server.listen(3333, () => {
    console.log("Server berjalan di http://localhost:3333");
})

