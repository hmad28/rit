import Link from 'next/link'
import './globals.css'
import styles from './layout.module.css'

export default function RootLayout({ children }) 
{ 

  return (
    <html lang="en">
    <head>
      <meta charSet="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Next.js</title>
      <link rel="stylesheet" href="global.css"></link>
    </head>
    <body>
      <div className={styles.bgNavbar}>
        <Link href="/">Home</Link>
        <Link href="/about">About</Link>
        <Link href="/contact">Contact</Link>
        <Link href="/state">Belajar State</Link>
        <Link href='/name'>Nama Saya</Link>
        <Link href='/css-inline'>CSS Inline</Link>
      </div>
      <img src="" alt=""/>
      {children}
    </body>
    </html>
  );
}
