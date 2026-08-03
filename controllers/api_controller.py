import re
from flask import Blueprint, request, jsonify
from models.contact import ContactMessage

api_blueprint = Blueprint('api', __name__)

@api_blueprint.route('/api/contact', methods=['POST'])
def submit_contact():
    data = request.get_json()
    
    if not data:
        return jsonify({'success': False, 'error': 'No data provided'}), 400
        
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    subject = data.get('subject', '').strip()
    message = data.get('message', '').strip()
    
    # Validation
    if not name:
        return jsonify({'success': False, 'error': 'Name is required'}), 400
    if not email:
        return jsonify({'success': False, 'error': 'Email is required'}), 400
    if not message:
        return jsonify({'success': False, 'error': 'Message is required'}), 400
    if not subject:
        subject = "No Subject" # Default if not filled in
        
    # Email regex validation
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if not re.match(email_regex, email):
         return jsonify({'success': False, 'error': 'Invalid email format'}), 400
         
    try:
        # Save to database using MVC model
        new_id = ContactMessage.create(name, email, subject, message)
        return jsonify({
            'success': True,
            'message': 'Thank you! Your message has been received successfully.',
            'id': new_id
        }), 201
    except Exception as e:
        return jsonify({'success': False, 'error': f'Database error: {str(e)}'}), 500
