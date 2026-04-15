import locationcss from './location.module.css'
export default function locationPage(){
  return(
      <div className={locationcss.container}>
        <div className={locationcss.content}>
            <div>
                <h1 className={locationcss.header}>Our Location</h1>
            </div>
            <div>
                Bogor, Indonesia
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