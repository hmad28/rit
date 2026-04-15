import contactcss from './contact.module.css'
export default function contactPage(){
  return(
      <div className={contactcss.container}>
        <div className={contactcss.content}>
            <div>
                <h1 className={contactcss.header}>Contact Us</h1>
            </div>
            <div className={contactcss.contact}>
                <div>
                    Contact us if you want to make something amazing!
                </div>
                <div>WA Admin : 08123456789</div>
                <div>
                    Lorem ipsum dolor sit amet consectetur adipisicing elit. 
                    At provident laborum quos sed laudantium aut pariatur eveniet ex magnam suscipit. 
                    Et nemo pariatur exercitationem incidunt, 
                    adipisci voluptatem facere odio blanditiis!
                </div>
            </div>
        </div>
      </div>
  )
}
