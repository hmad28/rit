import Link from 'next/link'
import styles from './layout.module.css'
import './globals.css'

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
      <div className={styles.header}>
        <div className={styles.logo}>
          <img src="./assets/H-ico.png" alt="logo"/>
        </div>
        <div className={styles.bgNavbar}>
          <Link href="/">Home</Link>
          <Link href="/about">About Us</Link>
          <Link href="/services">Services</Link>
          <Link href='/location'>Our Location</Link>
          <Link href="/contact">Contact Us</Link>
        </div>
      </div>
      <img src="" alt=""/>
      {children}
    </body>
    </html>
  );
}
