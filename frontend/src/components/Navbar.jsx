import { Link, useNavigate } from 'react-router-dom'
import { getToken, setAuthToken } from '../services/api'

function Navbar() {
  const navigate = useNavigate()
  const isLoggedIn = Boolean(getToken())

  const handleLogout = () => {
    setAuthToken(null)
    navigate('/login')
  }

  return (
    <header className="navbar">
      <div className="brand">Galaxy Gaming</div>

      <nav>
        <ul className="nav-links">
          <li><Link to="/">Home</Link></li>
          <li><Link to="/devices">Devices</Link></li>
          <li><Link to="/games">Games</Link></li>
          <li><Link to="/tournaments">Tournaments</Link></li>
          <li><Link to="/about">About</Link></li>
          {isLoggedIn ? (
            <>
              <li><Link to="/profile">Profile</Link></li>
              <li><button className="nav-button" onClick={handleLogout}>Logout</button></li>
            </>
          ) : (
            <>
              <li><Link to="/login">Login</Link></li>
              <li><Link to="/register">Register</Link></li>
            </>
          )}
        </ul>
      </nav>
    </header>
  )
}

export default Navbar
