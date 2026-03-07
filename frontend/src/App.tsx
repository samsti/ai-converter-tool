import { useState, useEffect, KeyboardEvent } from 'react'
import {
  ArrowLeftRight,
  Scale,
  Thermometer,
  Ruler,
  Gauge,
  FlaskConical,
  BadgeDollarSign,
  AlertTriangle,
  CheckCircle,
  ChevronDown,
  Bot,
} from 'lucide-react'
import './App.css'

const API_URL = 'http://localhost:8000'
const LS_MODEL_KEY = 'unitConverter.model'

interface ConversionApiResponse {
  result: string
  steps: string[]
}

interface Example {
  label: string
  icon: React.ReactNode
  query: string
}

const EXAMPLES: Example[] = [
  { label: 'Weight',      icon: <Scale size={20} />,           query: 'Convert 100 kg to lbs' },
  { label: 'Temperature', icon: <Thermometer size={20} />,     query: 'Convert 100 Celsius to Fahrenheit' },
  { label: 'Distance',    icon: <Ruler size={20} />,           query: 'Convert 5 meters to feet' },
  { label: 'Speed',       icon: <Gauge size={20} />,           query: 'Convert 60 mph to km/h' },
  { label: 'Volume',      icon: <FlaskConical size={20} />,    query: 'Convert 2 gallons to liters' },
  { label: 'Currency',    icon: <BadgeDollarSign size={20} />, query: 'Convert 50 USD to EUR' },
]

export default function App() {
  const [query, setQuery]         = useState('')
  const [result, setResult]       = useState('')
  const [steps, setSteps]         = useState<string[]>([])
  const [loading, setLoading]     = useState(false)
  const [error, setError]         = useState('')

  const [models, setModels]               = useState<string[]>([])
  const [selectedModel, setSelectedModel] = useState<string>('')
  const [modelsLoading, setModelsLoading] = useState(true)
  const [modelsError, setModelsError]     = useState('')

  // Fetch available models on mount
  useEffect(() => {
    const fetchModels = async () => {
      try {
        const res = await fetch(`${API_URL}/models`)
        if (!res.ok) {
          const body = await res.json().catch(() => ({}))
          throw new Error(body.detail ?? `Server error: ${res.status}`)
        }
        const data: { models: string[] } = await res.json()
        setModels(data.models)

        const saved = localStorage.getItem(LS_MODEL_KEY)
        if (saved && data.models.includes(saved)) {
          setSelectedModel(saved)
        } else if (data.models.length > 0) {
          setSelectedModel(data.models[0])
        }
      } catch (err: unknown) {
        const isNetwork =
          err instanceof TypeError &&
          (err.message.toLowerCase().includes('fetch') ||
            err.message.toLowerCase().includes('load failed'))
        setModelsError(
          isNetwork
            ? 'Cannot reach the backend. Make sure it is running at http://localhost:8000'
            : err instanceof Error ? err.message : 'Failed to load models.'
        )
      } finally {
        setModelsLoading(false)
      }
    }
    fetchModels()
  }, [])

  useEffect(() => {
    if (selectedModel) localStorage.setItem(LS_MODEL_KEY, selectedModel)
  }, [selectedModel])

  const runConversion = async (q: string) => {
    const trimmed = q.trim()
    if (!trimmed || !selectedModel) return

    setLoading(true)
    setError('')
    setResult('')
    setSteps([])

    try {
      const res = await fetch(`${API_URL}/convert`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: trimmed, model: selectedModel }),
      })

      if (!res.ok) {
        const body = await res.json().catch(() => ({}))
        throw new Error(body.detail ?? `Server error: ${res.status}`)
      }

      const data: ConversionApiResponse = await res.json()
      setResult(data.result)
      setSteps(data.steps ?? [])
    } catch (err: unknown) {
      const isNetwork =
        err instanceof TypeError &&
        (err.message.toLowerCase().includes('fetch') ||
          err.message.toLowerCase().includes('load failed') ||
          err.message.toLowerCase().includes('network') ||
          err.message.toLowerCase().includes('failed to fetch'))
      setError(
        isNetwork
          ? 'Cannot reach the backend. Make sure it is running at http://localhost:8000'
          : err instanceof Error ? err.message : 'An unexpected error occurred.'
      )
    } finally {
      setLoading(false)
    }
  }

  const handleKeyDown = (e: KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter') runConversion(query)
  }

  const handleExample = (example: Example) => {
    setQuery(example.query)
    runConversion(example.query)
  }

  const noModels = !modelsLoading && !modelsError && models.length === 0

  return (
    <div className="page">
      <div className="card">

        {/* Header */}
        <header className="header">
          <div className="header-icon">
            <ArrowLeftRight size={32} strokeWidth={2} />
          </div>
          <h1>AI Unit Converter</h1>
          <p>Ask in plain English — powered by a local LLM</p>
        </header>

        {/* Model selector */}
        <section className="model-section">
          <label className="model-label" htmlFor="model-select">
            <Bot size={13} strokeWidth={2.5} />
            Model
          </label>

          {modelsLoading && (
            <div className="model-loading">
              <span className="spinner-sm" /> Fetching models…
            </div>
          )}

          {modelsError && !modelsLoading && (
            <div className="status-box error-box model-error-box" role="alert">
              <AlertTriangle size={16} strokeWidth={2} className="status-icon-svg" />
              <span>{modelsError}</span>
            </div>
          )}

          {noModels && (
            <div className="status-box warn-box" role="alert">
              <AlertTriangle size={16} strokeWidth={2} className="status-icon-svg" />
              <span>
                No local Ollama models found. Pull one with{' '}
                <code>ollama pull llama3.2</code> and restart the backend.
              </span>
            </div>
          )}

          {!modelsLoading && models.length > 0 && (
            <div className="select-wrapper">
              <select
                id="model-select"
                className="model-select"
                value={selectedModel}
                onChange={(e) => setSelectedModel(e.target.value)}
                disabled={loading}
              >
                {models.map((m) => (
                  <option key={m} value={m}>{m}</option>
                ))}
              </select>
              <ChevronDown size={15} strokeWidth={2} className="select-chevron" />
            </div>
          )}
        </section>

        {/* Quick-select examples */}
        <section className="examples-section">
          <span className="examples-label">Quick examples</span>
          <div className="examples-grid">
            {EXAMPLES.map((ex) => (
              <button
                key={ex.label}
                className="example-btn"
                onClick={() => handleExample(ex)}
                disabled={loading || !selectedModel}
              >
                <span className="example-icon">{ex.icon}</span>
                <span className="example-label">{ex.label}</span>
              </button>
            ))}
          </div>
        </section>

        {/* Input */}
        <section className="input-section">
          <div className="input-row">
            <input
              className="query-input"
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="e.g. Convert 5 miles to km"
              disabled={loading || !selectedModel}
              autoFocus
            />
            <button
              className="convert-btn"
              onClick={() => runConversion(query)}
              disabled={loading || !query.trim() || !selectedModel}
            >
              {loading ? 'Converting…' : 'Convert'}
            </button>
          </div>
        </section>

        {/* Loading */}
        {loading && (
          <div className="status-box loading-box">
            <span className="spinner" aria-hidden="true" />
            <span>Thinking with <strong>{selectedModel}</strong>…</span>
          </div>
        )}

        {/* Error */}
        {!loading && error && (
          <div className="status-box error-box" role="alert">
            <AlertTriangle size={16} strokeWidth={2} className="status-icon-svg" />
            <span>{error}</span>
          </div>
        )}

        {/* Result */}
        {!loading && result && (
          <>
            <div className="status-box result-box">
              <CheckCircle size={16} strokeWidth={2} className="status-icon-svg" />
              <p className="result-text">{result}</p>
            </div>
            {steps.length > 0 && (
              <details className="steps-details">
                <summary className="steps-summary">Show steps ({steps.length})</summary>
                <ol className="steps-list">
                  {steps.map((step, i) => <li key={i} className="steps-item">{step}</li>)}
                </ol>
              </details>
            )}
          </>
        )}

      </div>
    </div>
  )
}
