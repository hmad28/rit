// memanggil library untuk protokol http, karena nanti akan dibuka di browser
const http = require('http')

// membuat server di node js
const server = http.createServer((request, response) => {
    // mengirimkan header response
    response.writeHead(200, { 'Content-Type': 'text/plain' })
    
    // mengirimkan body response
    response.end('Hello World! ini Node Js!')
})

// server akan mendengarkan pada port 3000
server.listen(3001, () => {
    console.log('Server berjalan di http://localhost:3000')
})