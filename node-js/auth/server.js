const http = require('http');
const url = require('url');
const bcrypt = require('bcrypt');
const connection = require('./db');
const { parse } = require('querystring');
const cookie = require('cookie');

const PORT = 3000;

const sessions = {};

const parseBody = (req, callback) => {
    let body = '';
    req.on('data', chunk => body += chunk);
    req.on('end', () => callback(parse(body)));
};

const origin = new Set([
    'http://localhost:5500',
    'http://127.0.0.1:5500',
])

const server = http.createServer((req, res) => {
    const parsedUrl = url.parse(req.url, true);
    const { pathname } = parsedUrl;
    const method = req.method;

    res.setHeader('Access-Control-Allow-Origin', origin.has(req.headers.origin) ? req.headers.origin : '' );
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
    res.setHeader('Access-Control-Allow-Credentials', 'true');
    res.setHeader('Content-Type', 'application/json');

    if (method === 'OPTIONS') {
        res.writeHead(204);
        return res.end();
    }

    if (pathname === '/api/auth/login' && method === 'POST') {
        parseBody(req, (body) => {
            const { username, password } = body;

            connection.query('SELECT * FROM users WHERE username = ?', [username], async (err, results) => {
                if (err || results.length === 0) {
                    res.statusCode = 401;
                    return res.end(JSON.stringify({ message: 'Invalid username or password' }));
                }

                const user = results[0];
                const match = await bcrypt.compare(password, user.password);

                if (!match) {
                    res.statusCode = 401;
                    return res.end(JSON.stringify({ message: 'Invalid username or password' }));
                }

                const sessionId = Math.random().toString(36).substring(2);
                sessions[sessionId] = user.id;

                res.setHeader('Set-Cookie', `session=${sessionId}; HttpOnly`);
                res.end(JSON.stringify({ message: 'Login successful' }));
            });
        });

    } else if (pathname === '/api/auth/logout' && method === 'POST') {
        const cookies = cookie.parse(req.headers.cookie || '');
        const sessionId = cookies.session;

        if (sessionId && sessions[sessionId]) {
            delete sessions[sessionId];
        }

        res.setHeader('Set-Cookie', 'session=; Max-Age=0');
        res.end(JSON.stringify({ message: 'Logout successful' }));

    } else if (pathname === '/api/auth/dashboard' && method === 'GET') {
        const cookies = cookie.parse(req.headers.cookie || '');
        const sessionId = cookies.session;

        if (!sessionId || !sessions[sessionId]) {
            res.statusCode = 401;
            return res.end(JSON.stringify({ message: 'Unauthorized' }));
        }

        const userId = sessions[sessionId];
        connection.query('SELECT id, username FROM users WHERE id = ?', [userId], (err, results) => {
            if (err || results.length === 0) {
                res.statusCode = 404;
                return res.end(JSON.stringify({ message: 'User not found' }));
            }

            res.end(JSON.stringify({ message: 'Welcome to Dashboard', user: results[0] }));
        });

    } else {
        res.statusCode = 404;
        res.end(JSON.stringify({ message: 'Endpoint not found' }));
    }
});

server.listen(PORT, () => {
    console.log(`Server running at https://localhost:${PORT}`);
});
