import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api, { getToken } from '../services/api'

function Devices() {
  const [devices, setDevices] = useState([])
  const [loading, setLoading] = useState(true)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const fetchDevices = async () => {
    try {
      setLoading(true)
      const data = await api.get('/devices/available/')
      setDevices(Array.isArray(data) ? data : [])
    } catch (err) {
      setError(err.message || 'Failed to load devices')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchDevices()
  }, [])

  const startSession = async (deviceId) => {
    setError('')
    setMessage('')

    if (!getToken()) {
      navigate('/login')
      return
    }

    try {
      await api.post('/sessions/start/', { device_id: deviceId })
      setMessage('Session started successfully.')
      fetchDevices()
    } catch (err) {
      setError(err.message || 'Error starting session')
    }
  }

  return (
    <section>
      <div className="section-header">
        <h2>Available Devices</h2>
        <p>Choose your preferred setup and start your gaming session.</p>
      </div>

      {message && <div className="success-box">{message}</div>}
      {error && <div className="error-box">{error}</div>}

      {loading ? (
        <p>Loading devices...</p>
      ) : devices.length === 0 ? (
        <p>No available devices right now.</p>
      ) : (
        <div className="card-grid">
          {devices.map((device) => (
            <div key={device.id} className="info-card">
              <span className="card-tag">{device.device_type}</span>
              <h3>{device.name}</h3>
              <p><strong>Specs:</strong> {device.specs}</p>
              <p><strong>Price / hour:</strong> {device.price_per_hour}</p>
              <p><strong>Status:</strong> {device.status}</p>
              <button className="primary-btn" onClick={() => startSession(device.id)}>
                Start Session
              </button>
            </div>
          ))}
        </div>
      )}
    </section>
  )
}

export default Devices
