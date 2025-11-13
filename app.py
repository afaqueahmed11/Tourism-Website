from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory
import os
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Configuration for file uploads
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Updated attractions data with proper image paths
ATTRACTIONS = [
    {
        'id': 1,
        'name': 'Nareri Lake',
        'description': 'Nareri Lake, nestled in the coastal belt of district Badin, Sindh, Pakistan, is a remarkable wetland of immense ecological importance. Accredited as a Ramsar lagoon under the Ramsar Convention, this once flourishing and green ecosystem served as a lifeline for the local communities and a haven for diverse flora and fauna. The lake is 190 kilometers away from Karachi and 40 kilometers to south of Badin and lies in coastal areas of district Badin. It is spread over area of 2,540 hector',
        'image': 'attractions/Nareri.jpg',
        'category': 'Archaeological',
        'location': 'Bhit Shah, Badin District',
        'best_time': 'October to March',
        'entry_fee': 'Free',
        'features': ['Ancient Ruins', 'Historical Significance', 'Archaeological Site']
    },
    {
        'id': 2,
        'name': 'Kot Ghulam Muhammad',
        'description': 'Historic town known for its traditional architecture and cultural significance in the region. The town showcases unique Sindhi architectural styles and local craftsmanship.',
        'image': 'attractions/kot-ghulam-muhammad.jpg',
        'category': 'Cultural',
        'location': 'Kot Ghulam Muhammad, Badin',
        'best_time': 'Year-round',
        'entry_fee': 'Free',
        'features': ['Traditional Architecture', 'Local Culture', 'Historical Town']
    },
    {
        'id': 3,
        'name': 'Indus River Delta',
        'description': 'Witness the beautiful landscapes where the mighty Indus River meets the Arabian Sea. This unique ecosystem is home to diverse wildlife and offers breathtaking natural scenery.',
        'image': 'attractions/indus-delta.jpg',
        'category': 'Natural',
        'location': 'Southern Badin District',
        'best_time': 'November to February',
        'entry_fee': 'Free',
        'features': ['River Delta', 'Wildlife', 'Natural Beauty', 'Bird Watching']
    },
    {
        'id': 4,
        'name': 'Sharif Tombs',
        'description': 'Ancient burial sites with intricate architecture that reflect the region\'s historical importance. These tombs showcase exquisite stone craftsmanship and Islamic architecture.',
        'image': 'attractions/sharif-tombs.jpg',
        'category': 'Historical',
        'location': 'Various locations in Badin',
        'best_time': 'October to April',
        'entry_fee': 'Free',
        'features': ['Historical Tombs', 'Islamic Architecture', 'Stone Carvings']
    },
    {
        'id': 5,
        'name': 'Sahiba Mahal',
        'description': 'Historical fortification that once served as a strategic military outpost in the region. The fort offers panoramic views and insights into the military history of Sindh.',
        'image': 'attractions/badin-fort.jpg',
        'category': 'Historical',
        'location': 'Badin City Center',
        'best_time': 'October to March',
        'entry_fee': 'Free',
        'features': ['Historical Fort', 'Military Architecture', 'Panoramic Views']
    },
    {
        'id': 6,
        'name': 'Sufi Shrines',
        'description': 'Visit the sacred shrines of Sufi saints that are important pilgrimage sites for locals. These spiritual centers host annual festivals and cultural events.',
        'image': 'attractions/sufi-shrines.jpg',
        'category': 'Religious',
        'location': 'Throughout Badin District',
        'best_time': 'Year-round (festivals in Spring)',
        'entry_fee': 'Free',
        'features': ['Spiritual Site', 'Cultural Events', 'Islamic Heritage']
    }
]

# Gallery images for the website
GALLERY_IMAGES = [
    {'id': 1, 'title': 'Traditional Craft', 'image': 'gallery/craft-1.jpg', 'category': 'Culture'},
    {'id': 2, 'title': 'Local Festival', 'image': 'gallery/festival-1.jpg', 'category': 'Events'},
    {'id': 3, 'title': 'Rural Landscape', 'image': 'gallery/landscape-1.jpg', 'category': 'Nature'},
    {'id': 4, 'title': 'Historical Architecture', 'image': 'gallery/architecture-1.jpg', 'category': 'Heritage'},
    {'id': 5, 'title': 'Local Market', 'image': 'gallery/market-1.jpg', 'category': 'Culture'},
    {'id': 6, 'title': 'Sunset View', 'image': 'gallery/sunset-1.jpg', 'category': 'Nature'}
]

feedback_list = []

@app.route('/')
def index():
    return render_template('index.html', 
                         attractions=ATTRACTIONS[:3], 
                         gallery_images=GALLERY_IMAGES[:4])

@app.route('/attractions')
def attractions():
    return render_template('attractions.html', attractions=ATTRACTIONS)

@app.route('/attraction/<int:attraction_id>')
def attraction_detail(attraction_id):
    attraction = next((a for a in ATTRACTIONS if a['id'] == attraction_id), None)
    if attraction:
        return render_template('attraction_detail.html', attraction=attraction)
    flash('Attraction not found!', 'error')
    return redirect(url_for('attractions'))

@app.route('/gallery')
def gallery():
    return render_template('gallery.html', gallery_images=GALLERY_IMAGES)

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        visit_date = request.form.get('visit-date')
        rating = request.form.get('rating')
        attraction = request.form.get('attraction')
        comments = request.form.get('comments')
        
        # Handle file upload
        photo = None
        if 'photo' in request.files:
            file = request.files['photo']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                photo = filename
        
        feedback_data = {
            'id': len(feedback_list) + 1,
            'name': name,
            'email': email,
            'visit_date': visit_date,
            'rating': rating,
            'attraction': attraction,
            'comments': comments,
            'photo': photo,
            'submitted_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        feedback_list.append(feedback_data)
        flash('Thank you for your feedback! We appreciate your input.', 'success')
        return redirect(url_for('feedback'))
    
    return render_template('feedback.html', attractions=ATTRACTIONS)

# NEW ROUTE: Handle AJAX feedback submission
@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    try:
        # Get form data
        name = request.form.get('name')
        email = request.form.get('email')
        visit_date = request.form.get('visit_date')
        rating = request.form.get('rating')
        attraction = request.form.get('attraction')
        comments = request.form.get('comments')
        
        # Validate required fields
        if not name or not email or not rating or not comments:
            return jsonify({
                'success': False, 
                'message': 'Please fill in all required fields.'
            }), 400
        
        # Handle file upload
        photo = None
        if 'photo' in request.files:
            file = request.files['photo']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                photo = filename
        
        # Create feedback entry
        feedback_data = {
            'id': len(feedback_list) + 1,
            'name': name,
            'email': email,
            'visit_date': visit_date,
            'rating': rating,
            'attraction': attraction,
            'comments': comments,
            'photo': photo,
            'submitted_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        feedback_list.append(feedback_data)
        
        # Print confirmation (for debugging)
        print(f"Feedback received from {name} ({email})")
        print(f"Rating: {rating}, Attraction: {attraction}")
        print(f"Comments: {comments}")
        
        # Return success response for AJAX
        return jsonify({
            'success': True, 
            'message': 'Feedback submitted successfully!'
        })
        
    except Exception as e:
        print(f"Error submitting feedback: {e}")
        return jsonify({
            'success': False, 
            'message': 'Error submitting feedback. Please try again.'
        }), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# API endpoints
@app.route('/api/feedback', methods=['GET'])
def get_feedback():
    """API endpoint to get all feedback (for admin purposes)"""
    return jsonify(feedback_list)

@app.route('/api/attractions')
def api_attractions():
    """API endpoint for attractions data"""
    return jsonify(ATTRACTIONS)

@app.route('/api/attractions/<int:attraction_id>')
def api_attraction_detail(attraction_id):
    """API endpoint for specific attraction details"""
    attraction = next((a for a in ATTRACTIONS if a['id'] == attraction_id), None)
    if attraction:
        return jsonify(attraction)
    return jsonify({'error': 'Attraction not found'}), 404

# Add this to ensure the server runs properly
if __name__ == '__main__':
    print("Starting Badin Tourism Server...")
    print("Visit: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)