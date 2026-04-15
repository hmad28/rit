import servicescss from './services.module.css'
export default function servicesPage(){
  return(
      <div className={servicescss.container}>
        <div className={servicescss.content}>
            <div>
                <h1 className={servicescss.header}>Services</h1>
            </div>
            <div>
                Web and Software Developer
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