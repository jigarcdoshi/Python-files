
import type {FormData} from "./App.tsx"

type PersonalProps = { 
    formData: FormData;
    handleOnChange: (field:string, value:string) => void; 
}

export function validatePersonal(formData: FormData): boolean{ 
    return formData.name.trim().length > 0 && 
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)
}

function Personal(props:PersonalProps) {
  const name = props.formData.name;
  const email = props.formData.email;


  return (
    <div>
      <h1>Personal</h1>
      <div className="review-row">
        <label> Full Name </label>
        <input type="text"
            value={name} 
            placeholder='Enter full Name'
            onChange={(event)=>{
                props.handleOnChange( "name", 
                    event?.currentTarget.value)}}
        />
        <label> Email </label>
        <input type="text"
            value={email}
            placeholder='name@example.com'
            onChange={(event) =>
                    props.handleOnChange("email", event.currentTarget.value)
                }
        />
        </div>
    </div>
  )
}

export default Personal
