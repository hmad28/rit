import styles from './contact.module.css'

export default function ContactPage() {
    return (
      <div className={styles.container}>
        <h1>Contact Page</h1>
        <div className="text">
          Contact me if you want to make something amazing!
        </div>
        <div>
          <a href="https://web.whatsapp.com/">WA Me</a>
        </div>
      </div>
    );
  }
  