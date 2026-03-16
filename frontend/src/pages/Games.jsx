function Games() {
  const games = [
    {
      title: 'EA Sports FC 25',
      genre: 'Sports',
      description: 'Competitive football matches for casual and ranked players.',
    },
    {
      title: 'Valorant',
      genre: 'FPS',
      description: 'Tactical team-based shooting with fast rounds and esports vibes.',
    },
    {
      title: 'Tekken 8',
      genre: 'Fighting',
      description: 'Intense 1v1 battles with local tournaments and training mode.',
    },
    {
      title: 'Fortnite',
      genre: 'Battle Royale',
      description: 'Fun squad matches and creative modes for community events.',
    },
  ]

  return (
    <section>
      <div className="section-header">
        <h2>Games</h2>
        <p>Featured games available in Galaxy Gaming.</p>
      </div>

      <div className="card-grid">
        {games.map((game) => (
          <div key={game.title} className="info-card">
            <span className="card-tag">{game.genre}</span>
            <h3>{game.title}</h3>
            <p>{game.description}</p>
          </div>
        ))}
      </div>
    </section>
  )
}

export default Games
