import { useState } from 'react'
import type { FormData } from './App';


const roles = ['Trader', 'Developer', 'Analyst'] as const
const experienceLevels = ['0-1 Years', '1–3 years', '3–5 years', '5+ years'] as const
type ProfessionalProps = { 
    formData: FormData;
    handleOnChange: (field: string, value:string) => void
}

function Professional(props: ProfessionalProps) {
  const selectedRole = props.formData.role; 
  const selectedExperience = props.formData.experience;

  return (
    <div>
      <h1>Professional</h1>
      <fieldset>
        <legend>Role</legend>
        {roles.map((role) => (
          <label key={role}>
            <input
              type="radio"
              name="role"
              value={role}
              checked={selectedRole === role}
              onChange={(event) => 
                props.handleOnChange("role", event?.currentTarget.value)}
            />
            {role}
          </label>
        ))}
      </fieldset>
      <label htmlFor="experience">Experience</label>
      <select
        id="experience"
        name="experience"
        value={selectedExperience}
        onChange={(event) => 
            props.handleOnChange("experience", event.currentTarget.value)}
      >
        <option value="" disabled>
          Select your experience
        </option>
        {experienceLevels.map((level) => (
          <option key={level} value={level}>
            {level}
          </option>
        ))}
      </select>
    </div>
  )
}

export default Professional
