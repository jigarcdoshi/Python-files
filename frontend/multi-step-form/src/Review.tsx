import type { FormData  } from "./App"
type ReviewProps = { 
    formData: FormData
}

function Review(props:ReviewProps) {
    const formData= props.formData;

  return (
    <div className="review-panel">
      <h1>Review</h1>
      {Object.entries(formData).map(([key, value]) => (
        <div className="review-row" key={key}>
          <span >{key}</span>
          <span className="review-value">{value}</span>
        </div>
      ))}
    </div>
  )
}

export default Review
