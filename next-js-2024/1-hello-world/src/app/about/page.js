import styles from './about.module.css'

export default function AboutPage() {
    return (
      <div className={styles.container}>
        <h1>About Page</h1>
        <div className={styles.text}>
          <p><i>Assalamu'alaikum warahmatullahi wabarakatuh.</i></p>
          <p>
            My name is Hammad, I'm a passionate student in learning IT. 
            In the future, I wanna become a Fullstack Developer in web and mobile app,
            Software Developer and Cyber Security expert. 
          </p>
          <p>
            Currently, I'm studying IT at Rumah IT Al-Imam Naafi' in Bogor, Indonesia.
            The skills that I've been studying: HTML, CSS, and Javascript.
          </p>
          <p>
            The skills that I want to master in the future PHP, SQL, Flutter, React, Next.js, Bootstrap, Tailwind, Laravel, Python, Typescript, C++,
            Ecmascript, kotlin.
          </p>
        </div>
      </div>
    );
  }
  