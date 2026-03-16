function Tournaments() {
  const tournaments = [
    {
      name: 'Weekend FC Cup',
      game: 'EA Sports FC 25',
      date: 'Every Friday - 8:00 PM',
      prize: 'Gaming hours + medals',
    },
    {
      name: 'Valorant Squad Clash',
      game: 'Valorant',
      date: 'Every Saturday - 7:00 PM',
      prize: 'Cash voucher + leaderboard points',
    },
    {
      name: 'Tekken Knockout Night',
      game: 'Tekken 8',
      date: 'Every Thursday - 9:00 PM',
      prize: 'Free VIP session',
    },
  ]

  return (
    <section>
      <div className="section-header">
        <h2>Tournaments</h2>
        <p>Join the latest gaming competitions and challenge your friends.</p>
      </div>

      <div className="card-grid">
        {tournaments.map((item) => (
          <div key={item.name} className="info-card">
            <h3>{item.name}</h3>
            <p><strong>Game:</strong> {item.game}</p>
            <p><strong>Date:</strong> {item.date}</p>
            <p><strong>Prize:</strong> {item.prize}</p>
          </div>
        ))}
      </div>
    </section>
  )
}

export default Tournaments
