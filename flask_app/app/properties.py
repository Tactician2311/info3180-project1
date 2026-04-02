import os
import uuid
from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from app import db
from app.models import Property
from app.forms import PropertyForm

properties_bp = Blueprint('properties', __name__)


def save_photo(photo_file):
    """Save uploaded photo and return the filename."""
    ext = os.path.splitext(secure_filename(photo_file.filename))[1]
    unique_filename = f"{uuid.uuid4().hex}{ext}"
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)
    photo_file.save(os.path.join(upload_folder, unique_filename))
    return unique_filename


@properties_bp.route('/properties/create', methods=['GET', 'POST'])
def create_property():
    form = PropertyForm()
    if form.validate_on_submit():
        filename = None
        if form.photo.data:
            filename = save_photo(form.photo.data)

        new_property = Property(
            title=form.title.data,
            description=form.description.data,
            no_of_rooms=form.no_of_rooms.data,
            no_of_bathrooms=form.no_of_bathrooms.data,
            location=form.location.data,
            price=form.price.data,
            property_type=form.property_type.data,
            photo=filename
        )
        db.session.add(new_property)
        db.session.commit()
        flash('Property was successfully added!', 'success')
        return redirect(url_for('properties.list_properties'))

    return render_template('properties/create.html', form=form)


@properties_bp.route('/properties')
def list_properties():
    properties = Property.query.all()
    return render_template('properties/index.html', properties=properties)


@properties_bp.route('/properties/<int:property_id>')
def view_property(property_id):
    prop = Property.query.get_or_404(property_id)
    return render_template('properties/view.html', property=prop)
