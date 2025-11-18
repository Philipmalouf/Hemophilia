from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, current_app
from admin_models import *
from admin_auth import login_required
from datetime import datetime
import os
import json

admin = Blueprint('admin', __name__)

@admin.route('/admin')
@login_required
def dashboard():
    # Get statistics
    stats = {
        'events_count': Event.query.filter_by(is_active=True).count(),
        'stories_count': PatientStory.query.filter_by(is_active=True).count(),
        'resources_count': Resource.query.filter_by(is_active=True).count(),
        'donations_count': Donation.query.count(),
        'support_requests_count': SupportRequest.query.filter_by(status='new').count(),
        'total_donations': db.session.query(db.func.sum(Donation.amount)).filter_by(status='completed').scalar() or 0
    }
    
    # Get recent activities
    recent_events = Event.query.filter_by(is_active=True).order_by(Event.event_date.desc()).limit(5).all()
    recent_stories = PatientStory.query.filter_by(is_active=True).order_by(PatientStory.created_at.desc()).limit(5).all()
    recent_donations = Donation.query.order_by(Donation.created_at.desc()).limit(5).all()
    recent_requests = SupportRequest.query.order_by(SupportRequest.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', 
                         stats=stats, 
                         recent_events=recent_events,
                         recent_stories=recent_stories,
                         recent_donations=recent_donations,
                         recent_requests=recent_requests)

# Homepage Content Management
@admin.route('/admin/homepage')
@login_required
def homepage_management():
    sections = HomepageContent.query.order_by(HomepageContent.order_index).all()
    return render_template('admin/homepage.html', sections=sections)

@admin.route('/admin/homepage/edit/<int:section_id>', methods=['GET', 'POST'])
@login_required
def edit_homepage_section(section_id):
    section = HomepageContent.query.get_or_404(section_id)
    
    if request.method == 'POST':
        section.title_en = request.form.get('title_en')
        section.title_ar = request.form.get('title_ar')
        section.content_en = request.form.get('content_en')
        section.content_ar = request.form.get('content_ar')
        section.image_url = request.form.get('image_url')
        section.order_index = int(request.form.get('order_index', 0))
        section.is_active = bool(request.form.get('is_active'))
        section.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Section updated successfully!', 'success')
        return redirect(url_for('admin.homepage_management'))
    
    return render_template('admin/edit_homepage_section.html', section=section)

# Events Management
@admin.route('/admin/events')
@login_required
def events_management():
    page = request.args.get('page', 1, type=int)
    events = Event.query.order_by(Event.event_date.desc()).paginate(
        page=page, per_page=10, error_out=False)
    return render_template('admin/events.html', events=events)

@admin.route('/admin/events/add', methods=['GET', 'POST'])
@login_required
def add_event():
    if request.method == 'POST':
        event = Event(
            title_en=request.form.get('title_en'),
            title_ar=request.form.get('title_ar'),
            description_en=request.form.get('description_en'),
            description_ar=request.form.get('description_ar'),
            event_date=datetime.strptime(request.form.get('event_date'), '%Y-%m-%dT%H:%M'),
            location_en=request.form.get('location_en'),
            location_ar=request.form.get('location_ar'),
            image_url=request.form.get('image_url'),
            is_featured=bool(request.form.get('is_featured')),
            is_active=bool(request.form.get('is_active'))
        )
        
        db.session.add(event)
        db.session.commit()
        flash('Event added successfully!', 'success')
        return redirect(url_for('admin.events_management'))
    
    return render_template('admin/add_event.html')

@admin.route('/admin/events/edit/<int:event_id>', methods=['GET', 'POST'])
@login_required
def edit_event(event_id):
    event = Event.query.get_or_404(event_id)
    
    if request.method == 'POST':
        event.title_en = request.form.get('title_en')
        event.title_ar = request.form.get('title_ar')
        event.description_en = request.form.get('description_en')
        event.description_ar = request.form.get('description_ar')
        event.event_date = datetime.strptime(request.form.get('event_date'), '%Y-%m-%dT%H:%M')
        event.location_en = request.form.get('location_en')
        event.location_ar = request.form.get('location_ar')
        event.image_url = request.form.get('image_url')
        event.is_featured = bool(request.form.get('is_featured'))
        event.is_active = bool(request.form.get('is_active'))
        event.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Event updated successfully!', 'success')
        return redirect(url_for('admin.events_management'))
    
    return render_template('admin/edit_event.html', event=event)

@admin.route('/admin/events/delete/<int:event_id>')
@login_required
def delete_event(event_id):
    event = Event.query.get_or_404(event_id)
    db.session.delete(event)
    db.session.commit()
    flash('Event deleted successfully!', 'success')
    return redirect(url_for('admin.events_management'))

# Patient Stories Management
@admin.route('/admin/stories')
@login_required
def stories_management():
    page = request.args.get('page', 1, type=int)
    stories = PatientStory.query.order_by(PatientStory.created_at.desc()).paginate(
        page=page, per_page=10, error_out=False)
    return render_template('admin/stories.html', stories=stories)

@admin.route('/admin/stories/add', methods=['GET', 'POST'])
@login_required
def add_story():
    if request.method == 'POST':
        story = PatientStory(
            patient_name=request.form.get('patient_name'),
            age=int(request.form.get('age', 0)) if request.form.get('age') else None,
            story_en=request.form.get('story_en'),
            story_ar=request.form.get('story_ar'),
            image_url=request.form.get('image_url'),
            is_featured=bool(request.form.get('is_featured')),
            is_active=bool(request.form.get('is_active'))
        )
        
        db.session.add(story)
        db.session.commit()
        flash('Patient story added successfully!', 'success')
        return redirect(url_for('admin.stories_management'))
    
    return render_template('admin/add_story.html')

@admin.route('/admin/stories/edit/<int:story_id>', methods=['GET', 'POST'])
@login_required
def edit_story(story_id):
    story = PatientStory.query.get_or_404(story_id)
    
    if request.method == 'POST':
        story.patient_name = request.form.get('patient_name')
        story.age = int(request.form.get('age', 0)) if request.form.get('age') else None
        story.story_en = request.form.get('story_en')
        story.story_ar = request.form.get('story_ar')
        story.image_url = request.form.get('image_url')
        story.is_featured = bool(request.form.get('is_featured'))
        story.is_active = bool(request.form.get('is_active'))
        story.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Patient story updated successfully!', 'success')
        return redirect(url_for('admin.stories_management'))
    
    return render_template('admin/edit_story.html', story=story)

@admin.route('/admin/stories/delete/<int:story_id>')
@login_required
def delete_story(story_id):
    story = PatientStory.query.get_or_404(story_id)
    db.session.delete(story)
    db.session.commit()
    flash('Patient story deleted successfully!', 'success')
    return redirect(url_for('admin.stories_management'))

# Resources Management
@admin.route('/admin/resources')
@login_required
def resources_management():
    page = request.args.get('page', 1, type=int)
    resources = Resource.query.order_by(Resource.created_at.desc()).paginate(
        page=page, per_page=10, error_out=False)
    return render_template('admin/resources.html', resources=resources)

@admin.route('/admin/resources/add', methods=['GET', 'POST'])
@login_required
def add_resource():
    if request.method == 'POST':
        resource = Resource(
            title_en=request.form.get('title_en'),
            title_ar=request.form.get('title_ar'),
            description_en=request.form.get('description_en'),
            description_ar=request.form.get('description_ar'),
            file_url=request.form.get('file_url'),
            resource_type=request.form.get('resource_type'),
            category=request.form.get('category'),
            is_active=bool(request.form.get('is_active'))
        )
        
        db.session.add(resource)
        db.session.commit()
        flash('Resource added successfully!', 'success')
        return redirect(url_for('admin.resources_management'))
    
    return render_template('admin/add_resource.html')

# Support Contacts Management
@admin.route('/admin/contacts')
@login_required
def contacts_management():
    contacts = SupportContact.query.order_by(SupportContact.contact_type).all()
    return render_template('admin/contacts.html', contacts=contacts)

@admin.route('/admin/contacts/add', methods=['GET', 'POST'])
@login_required
def add_contact():
    if request.method == 'POST':
        contact = SupportContact(
            contact_type=request.form.get('contact_type'),
            title_en=request.form.get('title_en'),
            title_ar=request.form.get('title_ar'),
            value=request.form.get('value'),
            is_primary=bool(request.form.get('is_primary')),
            is_active=bool(request.form.get('is_active'))
        )
        
        db.session.add(contact)
        db.session.commit()
        flash('Contact added successfully!', 'success')
        return redirect(url_for('admin.contacts_management'))
    
    return render_template('admin/add_contact.html')

# Donations Management
@admin.route('/admin/donations')
@login_required
def donations_management():
    page = request.args.get('page', 1, type=int)
    donations = Donation.query.order_by(Donation.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False)
    return render_template('admin/donations.html', donations=donations)

# Support Requests Management
@admin.route('/admin/support-requests')
@login_required
def support_requests_management():
    page = request.args.get('page', 1, type=int)
    requests = SupportRequest.query.order_by(SupportRequest.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False)
    return render_template('admin/support_requests.html', requests=requests)

@admin.route('/admin/support-requests/update-status/<int:request_id>', methods=['POST'])
@login_required
def update_request_status(request_id):
    request_obj = SupportRequest.query.get_or_404(request_id)
    new_status = request.form.get('status')
    
    if new_status in ['new', 'in_progress', 'resolved']:
        request_obj.status = new_status
        request_obj.updated_at = datetime.utcnow()
        db.session.commit()
        flash('Request status updated successfully!', 'success')
    
    return redirect(url_for('admin.support_requests_management'))

# Media Management
@admin.route('/admin/media')
@login_required
def media_management():
    page = request.args.get('page', 1, type=int)
    media_files = MediaFile.query.order_by(MediaFile.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False)
    return render_template('admin/media.html', media_files=media_files)

# Website Settings
@admin.route('/admin/settings')
@login_required
def website_settings():
    settings = WebsiteSetting.query.all()
    return render_template('admin/settings.html', settings=settings)

@admin.route('/admin/settings/update', methods=['POST'])
@login_required
def update_settings():
    for key, value in request.form.items():
        setting = WebsiteSetting.query.filter_by(key=key).first()
        if setting:
            if setting.setting_type == 'json':
                setting.value_en = json.dumps(value)
            else:
                setting.value_en = value
            setting.updated_at = datetime.utcnow()
    
    db.session.commit()
    flash('Settings updated successfully!', 'success')
    return redirect(url_for('admin.website_settings'))
