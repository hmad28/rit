import aboutcss from './about.module.css'
export default function aboutPage(){
  return(
      <div className={aboutcss.container}>
        <div className={aboutcss.content}>
            <div>
                <h1 className={aboutcss.header}>About Us</h1>
            </div>
            <div>
                Owner : Hammad
                
            </div>
            <div>
                    Lorem ipsum dolor sit amet consectetur adipisicing elit. 
                    At provident laborum quos sed laudantium aut pariatur eveniet ex magnam suscipit. 
                    Et nemo pariatur exercitationem incidunt, 
                    adipisci voluptatem facere odio blanditiis!
                </div>
        </div>
    </div>
  )
}