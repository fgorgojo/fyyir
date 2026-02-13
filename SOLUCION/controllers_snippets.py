# Snippets de controladores para pegar en app.py
import app
from flask import render_template, request, flash, redirect, url_for
from forms import VenueForm, ArtistForm, ShowForm
from datetime import datetime
from models import db, Venue, Artist, Show

# ---------------- Venues ----------------
@app.route("/venues")
def venues():
    rows = db.session.query(Venue.city, Venue.state).distinct().all()
    data = []
    for city, state in rows:
        venues_in_area = Venue.query.filter_by(city=city, state=state).order_by(Venue.name).all()
        data.append({
            "city": city,
            "state": state,
            "venues": [
                {
                    "id": v.id,
                    "name": v.name,
                    "num_upcoming_shows": Show.query.filter(Show.venue_id==v.id, Show.start_time>datetime.utcnow()).count()
                }
                for v in venues_in_area
            ],
        })
    return render_template("pages/venues.html", areas=data)

@app.route("/venues/search", methods=["POST"]) 
def search_venues():
    term = request.form.get("search_term", "")
    matches = Venue.query.filter(Venue.name.ilike(f"%{term}%")).all()
    response = {
        "count": len(matches),
        "data": [
            {
                "id": v.id,
                "name": v.name,
                "num_upcoming_shows": Show.query.filter(Show.venue_id==v.id, Show.start_time>datetime.utcnow()).count()
            }
            for v in matches
        ],
    }
    return render_template("pages/search_venues.html", results=response, search_term=term)

@app.route("/venues/<int:venue_id>")
def show_venue(venue_id):
    v = Venue.query.get_or_404(venue_id)
    past_shows = (
        db.session.query(Show, Artist)
        .join(Artist, Show.artist_id == Artist.id)
        .filter(Show.venue_id == v.id, Show.start_time <= datetime.utcnow())
        .all()
    )
    upcoming_shows = (
        db.session.query(Show, Artist)
        .join(Artist, Show.artist_id == Artist.id)
        .filter(Show.venue_id == v.id, Show.start_time > datetime.utcnow())
        .all()
    )
    data = {
        "id": v.id,
        "name": v.name,
        "genres": v.genres,
        "address": v.address,
        "city": v.city,
        "state": v.state,
        "phone": v.phone,
        "website": v.website,
        "facebook_link": v.facebook_link,
        "seeking_talent": v.seeking_talent,
        "seeking_description": v.seeking_description,
        "image_link": v.image_link,
        "past_shows": [
            {"artist_id": a.id, "artist_name": a.name, "artist_image_link": a.image_link, "start_time": s.start_time.strftime("%Y-%m-%d %H:%M:%S")}
            for s, a in past_shows
        ],
        "upcoming_shows": [
            {"artist_id": a.id, "artist_name": a.name, "artist_image_link": a.image_link, "start_time": s.start_time.strftime("%Y-%m-%d %H:%M:%S")}
            for s, a in upcoming_shows
        ],
        "past_shows_count": len(past_shows),
        "upcoming_shows_count": len(upcoming_shows),
    }
    return render_template("pages/show_venue.html", venue=data)

# ---------------- Artists ----------------
@app.route("/artists")
def artists():
    data = [{"id": a.id, "name": a.name} for a in Artist.query.order_by(Artist.name).all()]
    return render_template("pages/artists.html", artists=data)

@app.route("/artists/search", methods=["POST"]) 
def search_artists():
    term = request.form.get("search_term", "")
    matches = Artist.query.filter(Artist.name.ilike(f"%{term}%")).all()
    response = {
        "count": len(matches),
        "data": [
            {
                "id": a.id,
                "name": a.name,
                "num_upcoming_shows": Show.query.filter(Show.artist_id==a.id, Show.start_time>datetime.utcnow()).count()
            }
            for a in matches
        ],
    }
    return render_template("pages/search_artists.html", results=response, search_term=term)

@app.route("/artists/<int:artist_id>")
def show_artist(artist_id):
    a = Artist.query.get_or_404(artist_id)
    past_shows = (
        db.session.query(Show, Venue)
        .join(Venue, Show.venue_id == Venue.id)
        .filter(Show.artist_id == a.id, Show.start_time <= datetime.utcnow())
        .all()
    )
    upcoming_shows = (
        db.session.query(Show, Venue)
        .join(Venue, Show.venue_id == Venue.id)
        .filter(Show.artist_id == a.id, Show.start_time > datetime.utcnow())
        .all()
    )
    data = {
        "id": a.id,
        "name": a.name,
        "genres": a.genres,
        "city": a.city,
        "state": a.state,
        "phone": a.phone,
        "website": a.website,
        "facebook_link": a.facebook_link,
        "seeking_venue": a.seeking_venue,
        "seeking_description": a.seeking_description,
        "image_link": a.image_link,
        "past_shows": [
            {"venue_id": v.id, "venue_name": v.name, "venue_image_link": v.image_link, "start_time": s.start_time.strftime("%Y-%m-%d %H:%M:%S")}
            for s, v in past_shows
        ],
        "upcoming_shows": [
            {"venue_id": v.id, "venue_name": v.name, "venue_image_link": v.image_link, "start_time": s.start_time.strftime("%Y-%m-%d %H:%M:%S")}
            for s, v in upcoming_shows
        ],
        "past_shows_count": len(past_shows),
        "upcoming_shows_count": len(upcoming_shows),
    }
    return render_template("pages/show_artist.html", artist=data)

# ---------------- Shows ----------------
@app.route("/shows")
def shows():
    rows = (
        db.session.query(Show, Venue, Artist)
        .join(Venue, Show.venue_id == Venue.id)
        .join(Artist, Show.artist_id == Artist.id)
        .order_by(Show.start_time.desc())
        .all()
    )
    data = [
        {
            "venue_id": v.id,
            "venue_name": v.name,
            "artist_id": a.id,
            "artist_name": a.name,
            "artist_image_link": a.image_link,
            "start_time": s.start_time.strftime("%Y-%m-%d %H:%M:%S"),
        }
        for s, v, a in rows
    ]
    return render_template("pages/shows.html", shows=data)

# -------- Create forms (Venues/Artists/Shows) --------
@app.route("/venues/create", methods=["GET"]) 
def create_venue_form():
    return render_template("forms/new_venue.html", form=VenueForm())

@app.route("/venues/create", methods=["POST"]) 
def create_venue_submission():
    form = VenueForm()
    if form.validate_on_submit():
        try:
            v = Venue(
                name=form.name.data,
                city=form.city.data,
                state=form.state.data,
                address=form.address.data,
                phone=form.phone.data,
                image_link=form.image_link.data,
                facebook_link=form.facebook_link.data,
                website=form.website_link.data,
                genres=form.genres.data or [],
                seeking_talent=form.seeking_talent.data or False,
                seeking_description=form.seeking_description.data,
            )
            db.session.add(v)
            db.session.commit()
            flash(f"Venue {v.name} was successfully listed!")
            return redirect(url_for("show_venue", venue_id=v.id))
        except Exception as e:
            db.session.rollback()
            flash("An error occurred. Venue could not be listed.")
    else:
        flash("Please correct the errors in the form.")
    return render_template("forms/new_venue.html", form=form)

@app.route("/artists/create", methods=["GET"]) 
def create_artist_form():
    return render_template("forms/new_artist.html", form=ArtistForm())

@app.route("/artists/create", methods=["POST"]) 
def create_artist_submission():
    form = ArtistForm()
    if form.validate_on_submit():
        try:
            a = Artist(
                name=form.name.data,
                city=form.city.data,
                state=form.state.data,
                phone=form.phone.data,
                image_link=form.image_link.data,
                facebook_link=form.facebook_link.data,
                website=form.website_link.data,
                genres=form.genres.data or [],
                seeking_venue=form.seeking_venue.data or False,
                seeking_description=form.seeking_description.data,
            )
            db.session.add(a)
            db.session.commit()
            flash(f"Artist {a.name} was successfully listed!")
            return redirect(url_for("show_artist", artist_id=a.id))
        except Exception as e:
            db.session.rollback()
            flash("An error occurred. Artist could not be listed.")
    else:
        flash("Please correct the errors in the form.")
    return render_template("forms/new_artist.html", form=form)

@app.route("/shows/create", methods=["GET"]) 
def create_shows():
    return render_template("forms/new_show.html", form=ShowForm())

@app.route("/shows/create", methods=["POST"]) 
def create_show_submission():
    form = ShowForm()
    if form.validate_on_submit():
        try:
            s = Show(
                artist_id=form.artist_id.data,
                venue_id=form.venue_id.data,
                start_time=form.start_time.data,
            )
            db.session.add(s)
            db.session.commit()
            flash("Show was successfully listed!")
            return redirect(url_for("shows"))
        except Exception:
            db.session.rollback()
            flash("An error occurred. Show could not be listed.")
    else:
        flash("Please correct the errors in the form.")
    return render_template("forms/new_show.html", form=form)



@app.route('/venues/<int:venue_id>', methods=['DELETE'])
def delete_venue(venue_id):
    try:
        v = Venue.query.get_or_404(venue_id)
        db.session.delete(v)
        db.session.commit()
        return jsonify({"success": True}), 200
    except Exception as e:
        db.session.rollback()
        app.logger.exception(e)
        return jsonify({"success": False, "error": "Could not delete venue"}), 5


# --------- DELETE Venue (AJAX-friendly) ----------
@app.route('/venues/<int:venue_id>', methods=['DELETE'])
def delete_venue(venue_id):
    try:
        v = Venue.query.get_or_404(venue_id)
        db.session.delete(v)
        db.session.commit()
        return jsonify({"success": True}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": "Could not delete venue"}), 500



@app.route('/artists/<int:artist_id>/edit', methods=['POST'])
def edit_artist_submission(artist_id):
    form = ArtistForm()
    a = Artist.query.get_or_404(artist_id)

    if form.validate_on_submit():
        try:
            a.name = form.name.data
            a.city = form.city.data
            a.state = form.state.data
            a.phone = form.phone.data
            a.image_link = form.image_link.data
            a.facebook_link = form.facebook_link.data
            a.website = form.website_link.data
            a.genres = form.genres.data or []
            a.seeking_venue = form.seeking_venue.data or False
            a.seeking_description = form.seeking_description.data

            db.session.commit()
            flash(f'Artist "{a.name}" was successfully updated!')
            return redirect(url_for('show_artist', artist_id=a.id))
        except Exception as e:
            db.session.rollback()
            app.logger.exception(e)
            flash('An error occurred. Artist could not be updated.')
    else:
        flash('Please correct the errors in the form.')

    # Si falla la validación o el commit, re-renderiza el form con datos actuales
    return render_template('forms/edit_artist.html', form=form, artist=a)

# -------- Edit: Artists --------
@app.route('/artists/<int:artist_id>/edit', methods=['POST'])
def edit_artist_submission(artist_id):
    form = ArtistForm()
    a = Artist.query.get_or_404(artist_id)

    if not validate_form(form):
        flash("Please correct the errors in the form.")
        return render_template("forms/edit_artist.html", form=form, artist=a)

    try:
        a.name = form.name.data
        a.city = form.city.data
        a.state = form.state.data
        a.phone = form.phone.data
        a.image_link = form.image_link.data
        a.facebook_link = form.facebook_link.data
        a.website = form.website_link.data
        a.genres = form.genres.data or []
        a.seeking_venue = form.seeking_venue.data or False
        a.seeking_description = form.seeking_description.data

        db.session.commit()
        flash(f'Artist "{a.name}" was successfully updated!')
        return redirect(url_for('show_artist', artist_id=a.id))
    except:
        db.session.rollback()
        flash('An error occurred. Artist could not be updated.')
        return render_template('forms/edit_artist.html', form=form, artist=a)






@app.route('/venues/<int:venue_id>/edit', methods=['GET'])
def edit_venue(venue_id):
    v = Venue.query.get_or_404(venue_id)
    form = VenueForm(obj=v)  # precarga automática de campos

    # Ajuste si los nombres de campos del form difieren de los del modelo:
    form.website_link.data = v.website
    form.genres.data = v.genres or []
    form.seeking_talent.data = v.seeking_talent
    form.seeking_description.data = v.seeking_description

    return render_template('forms/edit_venue.html', form=form, venue=v)    

@app.route('/venues/<int:venue_id>/edit', methods=['POST'])
def edit_venue_submission(venue_id):
    form = VenueForm()
    v = Venue.query.get_or_404(venue_id)

    if form.validate_on_submit():
        try:
            v.name = form.name.data
            v.city = form.city.data
            v.state = form.state.data
            v.address = form.address.data
            v.phone = form.phone.data
            v.image_link = form.image_link.data
            v.facebook_link = form.facebook_link.data
            v.website = form.website_link.data
            v.genres = form.genres.data or []
            v.seeking_talent = form.seeking_talent.data or False
            v.seeking_description = form.seeking_description.data

            db.session.commit()
            flash(f'Venue "{v.name}" was successfully updated!')
            return redirect(url_for('show_venue', venue_id=v.id))
        except Exception as e:
            db.session.rollback()
            app.logger.exception(e)
            flash('An error occurred. Venue could not be updated.')
    else:
        flash('Please correct the errors in the form.')

    return render_template('forms/edit_venue.html', form=form, venue=v)