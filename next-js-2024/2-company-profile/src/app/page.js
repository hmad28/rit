import homecss from './page.module.css'
export default function homePage(){
  return(
      <div className={homecss.container}>
        <div className={homecss.content}>
          <div>
            <h1 className={homecss.header}>Welcome to Our Company Profile</h1>
          </div>
          <div>
            hello there, 
            Lorem ipsum dolor sit amet consectetur adipisicing elit. 
            At provident laborum quos sed laudantium aut pariatur eveniet ex magnam suscipit. 
            Et nemo pariatur exercitationem incidunt, 
            adipisci voluptatem facere odio blanditiis!
          </div>
        </div>
      </div>
  )
}