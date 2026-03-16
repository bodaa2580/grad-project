import { Link } from 'react-router-dom'

function Home() {
  return (
    <section className="hero">
      <div className="hero-card">
        <span className="badge">Graduation Project</span>
        <h1>Welcome to Galaxy Gaming</h1>
        <p>
          Book your device, manage your wallet, follow tournaments, and explore the latest games
          in one place.
        </p>
        <div className="hero-actions">
          <Link className="primary-btn" to="/devices">Browse Devices</Link>
          <Link className="secondary-btn" to="/games">Explore Games</Link>
        </div>
      </div>

      <div className="feature-grid">
        <div className="feature-card">
          <h3>Fast Booking</h3>
          <p>Start a session in seconds and track your gaming time from your account.</p>
        </div>
        <div className="feature-card">
          <h3>Wallet System</h3>
          <p>Top up your balance and use it directly to start sessions on available devices.</p>
        </div>
        <div className="feature-card">
          <h3>Community Events</h3>
          <p>Check tournaments, schedules, and featured games in the gaming lounge.</p>
        </div>
      </div>
    </section>
  )
}

export default Home
