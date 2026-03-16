import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api, { getToken } from '../services/api'

function Profile() {
  const [profile, setProfile] = useState(null)
  const [sessions, setSessions] = useState([])
  const [topupAmount, setTopupAmount] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')
  const navigate = useNavigate()

  const loadProfileData = async () => {
    if (!getToken()) {
      navigate('/login')
      return
    }

    try {
      setLoading(true)
      setError('')

      const [profileData, sessionsData] = await Promise.all([
        api.get('/accounts/me/'),
        api.get('/sessions/my-sessions/'),
      ])

      setProfile(profileData)
      setSessions(Array.isArray(sessionsData) ? sessionsData : [])
    } catch (err) {
      setError(err.message || 'Failed to load profile')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadProfileData()
  }, [])

  const handleTopup = async (e) => {
    e.preventDefault()
    setError('')
    setMessage('')

    try {
      await api.post('/accounts/topup/', { amount: topupAmount })
      setTopupAmount('')
      setMessage('Wallet topped up successfully.')
      loadProfileData()
    } catch (err) {
      setError(err.message || 'Top up failed')
    }
  }

  const handleStopSession = async (sessionId) => {
    setError('')
    setMessage('')

    try {
      await api.post(`/sessions/stop/${sessionId}/`, {})
      setMessage('Session stopped successfully.')
      loadProfileData()
    } catch (err) {
      setError(err.message || 'Failed to stop session')
    }
  }

  if (loading) return <p>Loading profile...</p>
  if (!profile) return <p>Profile data is unavailable.</p>

  return (
    <section>
      <div className="section-header">
        <h2>My Profile</h2>
        <p>Manage your account, wallet, and gaming sessions.</p>
      </div>

      {message && <div className="success-box">{message}</div>}
      {error && <div className="error-box">{error}</div>}

      <div className="card-grid two-columns">
        <div className="info-card">
          <h3>Account Info</h3>
          <p><strong>Username:</strong> {profile.username}</p>
          <p><strong>Email:</strong> {profile.email}</p>
          <p><strong>Phone:</strong> {profile.phone || 'Not provided'}</p>
          <p><strong>Role:</strong> {profile.role}</p>
          <p><strong>Wallet Balance:</strong> {profile.wallet_balance}</p>
        </div>

        <div className="info-card">
          <h3>Wallet Top Up</h3>
          <form onSubmit={handleTopup} className="site-form compact-form">
            <input
              type="number"
              step="0.01"
              min="1"
              placeholder="Enter amount"
              value={topupAmount}
              onChange={(e) => setTopupAmount(e.target.value)}
            />
            <button type="submit" className="primary-btn">Top Up</button>
          </form>
        </div>
      </div>

      <div className="section-header small-gap">
        <h3>My Sessions</h3>
      </div>

      {sessions.length === 0 ? (
        <p>No sessions yet.</p>
      ) : (
        <div className="card-grid">
          {sessions.map((session) => (
            <div key={session.id} className="info-card">
              <h3>{session.device_name}</h3>
              <p><strong>Status:</strong> {session.status}</p>
              <p><strong>Started At:</strong> {session.started_at || '-'}</p>
              <p><strong>Ended At:</strong> {session.ended_at || '-'}</p>
              <p><strong>Total Cost:</strong> {session.total_cost ?? '-'}</p>
              {session.status === 'active' && (
                <button className="primary-btn" onClick={() => handleStopSession(session.id)}>
                  Stop Session
                </button>
              )}
            </div>
          ))}
        </div>
      )}
    </section>
  )
}

export default Profile
