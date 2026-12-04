import { useState } from 'react'
import './App.css'
import Personal, { validatePersonal } from './Personal';
import Professional from './Professional';
import Review from './Review';
import Securities from './Securities';
import Modal from './Modal';
export type FormData = {
  name: string;
  email: string;
  role: string;
  experience: string;
}

function App() {
  const [step, setStep] = useState(0)
  const [formData, setFormData] = useState<FormData>({
    name: "",
    email: "",
    role: "",
    experience: ""
  })
  const [isOpen, setIsOpen] = useState(false)


  function handleOnChange(field: string, value: string) {
    setFormData(prev => {
      const newData = {
        ...prev,
        [field]: value
      }
      console.log(newData)
      return newData
    })
  }

  function validate(){ 
    if ((step == 0 && !validatePersonal(formData)) )
      return
    setStep( prev => Math.min(prev+1, 2) )
  }

  return (
    <div className="wizard">
      {step === 0 && (
        <Personal
          formData={formData}
          handleOnChange={handleOnChange}
        />
      )}

      {step === 1 && (
        <Professional 
          formData={formData} 
          handleOnChange={handleOnChange}/>
      )}

      {step === 2 && <Review formData={formData}/>}

      <div className="wizard-actions">
        <button
          onClick={() => setStep(prev =>
            Math.max(0, prev - 1))}
        >
          Back
        </button>

        <button
          onClick={() => validate()}
        >
          Next
        </button>
      </div>
      <div>
            <h1> Securities Dashboard </h1>
            <button onClick={()=>setIsOpen(true)}>Open Modal </button>
            <Modal 
              isOpen={isOpen} 
              onClose={()=>setIsOpen(false)}>
              <h2> Add Security</h2> 
              <p>Enter a security to add to your Watchlist.</p>
            </Modal>
      </div>
      <div>
          <Securities />
      </div>


    </div>
  );
}

export default App
