const http = require('http')

const PORT = 9999

const server = http.createServer((req, res) => {
    // res.writeHead(200, {key:value})
    // artinya ingin mengirim output dgn bentuk text, 99% json
    res.writeHead(200, {'Content-Type':'text/plain'})
    res.end('berhasil')
})

server.listen(PORT, () => {
    console.log('server jalan di http://localhost:9999')
})