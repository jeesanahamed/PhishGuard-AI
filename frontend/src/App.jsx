import { useState } from 'react'
import './App.css'

function App() {
  const [email, setEmail] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const analyzeEmail = async () => {
    if (!email.trim()) {
      setError('Please enter an email to analyze.')
      setResult(null)
      return
    }

    if (email.trim().length < 10) {
  setError('Please enter at least 10 characters.')
  setResult(null)
  return
}


    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await fetch(
        'http://127.0.0.1:8000/analyze',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            email_content: email
          })
        }
      )

      if (!response.ok) {
        throw new Error('Analysis failed. Please try again.')
      }

      const data = await response.json()
      setResult(data)

    } catch (err) {
      setError('Cannot connect to backend. Please check the server.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <nav className="navbar">
        <h2>🛡️ PhishGuard AI</h2>
        <span>AI Cybersecurity System</span>
      </nav>

      <main className="main-content">
        <h1>AI Phishing Email Detection</h1>

        <p className="subtitle">
          Protect yourself from malicious emails
          using Artificial Intelligence.
        </p>

        <div className="analyzer-card">
          <h2>Email Analyzer</h2>

          <p>
            Paste your email content below
            to analyze potential threats.
          </p>

          <textarea
            placeholder="Paste your email content here..."
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />

          <p className="character-count">Characters: {email.length}</p>

          <button onClick={analyzeEmail} disabled={loading}>
          {loading ? (
  <>
    <span className="spinner"></span>
    Analyzing...
  </>
) : (
  'Analyze Email'
)}
          </button>

          <button
  className="clear-button"
  onClick={() => {
    setEmail('')
    setResult(null)
    setError('')
  }}
>
  Clear Email
</button>


          {error && <p>{error}</p>}

          {result && (
            <div className="result">
              <h2>Analysis Result</h2>
              <p>Result: {result.result}</p>
              <p>Risk Level:{' '}<strong className={`risk-${result.risk_level.toLowerCase()}`}>{result.risk_level}</strong></p>
              <p>Detected Keywords: {result.detected_keywords.join(', ') || 'None'}</p>
              <p>Confidence: <strong>{result.confidence}%</strong></p>
              <p>
  Threat Probability:{" "}
  <strong>{result.threat_probability}%</strong>
</p>

              <p>{result.message}</p>
            </div>
          )}
        </div>

        <div className="security-notice">
  <p>
    ⚠️ Security Notice: This tool provides preliminary
    email analysis. Always verify suspicious emails
    before clicking links or sharing personal information.
  </p>
</div>

      </main>
    </div>
  )
}

export default App