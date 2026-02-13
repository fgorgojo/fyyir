# seed.py (opcional)
from app import app
from models import db, Venue, Artist, Show
from datetime import datetime, timedelta

with app.app_context():
    v = Venue(name="The Musical Hop", city="San Francisco", state="CA",
              address="1015 Folsom Street", phone="123-123-1234",
              genres=["Jazz", "Reggae", "Swing"], seeking_talent=True)
    a = Artist(name="Guns N Petals", city="San Francisco", state="CA",
               phone="326-123-5000", genres=["Rock n Roll"], seeking_venue=True)
    db.session.add_all([v, a]); db.session.commit()

    s = Show(venue_id=v.id, artist_id=a.id, start_time=datetime.utcnow() + timedelta(days=7))
    db.session.add(s); db.session.commit()
    print("Seed OK")