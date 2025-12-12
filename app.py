from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this to a random secret key

# Load projects data
def load_projects():
    projects_data = [
        {
            'id': 1,
            'slug': 'university-job-portal',
            'title': 'University of Gondar Job Portal',
            'short_description': 'A comprehensive job portal platform connecting students with career opportunities and internships',
            'description': 'A full-featured job portal developed for University of Gondar to bridge the gap between students and employers. The platform facilitates job postings, applications, career counseling, and internship opportunities specifically tailored for university students and fresh graduates.',
            'technologies': ['React.js', 'Next.js', 'Tailwind CSS', 'Node.js', 'PostgreSQL', 'Express.js', 'JWT', 'AWS S3'],
            'category': 'web',
            'image_url': '/static/images/projects/UoG-jobportal.jpg" alt="Test" height="200"',
            'github_url': 'https://github.com/Yabu1212/uog-job-portal',
            'live_url': 'https://careers.uog.edu.et',
            'features': [
                'Role-based authentication (Student, Employer, Admin)',
                'Advanced job search with filters',
                'Real-time notifications',
                'Resume builder and portfolio showcase',
                'Employer dashboard',
                'Admin panel with analytics',
                'Chat/messaging system',
                'Career counseling scheduling',
                'Interview scheduling',
                'Placement statistics dashboard'
            ],
            'date': '2025-11-20'
        },
        {
            'id': 2,
            'slug': 'e-commerce-api',
            'title': 'E-commerce REST API',
            'short_description': 'A complete RESTful API for an e-commerce platform with authentication and payment integration',
            'description': 'A robust REST API built with Flask that powers a full-featured e-commerce platform. Includes user authentication, product management, shopping cart, order processing, and payment gateway integration.',
            'technologies': ['Python', 'Flask', 'SQLAlchemy', 'JWT', 'Stripe API', 'PostgreSQL'],
            'category': 'api',
            'img src="/static/images/projects/project2.jpg"'
            'github_url': 'https://github.com/Yabu1212/ecommerce-api',
            'live_url': 'https://api.ecommerce.example.com',
            'features': [
                'JWT-based authentication',
                'Role-based access control',
                'Product search and filtering',
                'Shopping cart functionality',
                'Order management system',
                'Payment processing with Stripe'
            ],
            'date': '2024-02-20'
        },
        {
            'id': 3,
            'slug': 'portfolio-website',
            'title': 'Portfolio Website',
            'short_description': 'A responsive portfolio website built with Flask and modern frontend technologies',
            'description': 'A fully responsive portfolio website showcasing projects, skills, and experience. Built with Flask backend and modern frontend technologies for optimal performance and user experience.',
            'technologies': ['Python', 'Flask', 'HTML5', 'CSS3', 'JavaScript', 'SQLite'],
            'category': 'web',
            'image_url': '/static/images/projects/project3.jpg',
            'github_url': 'https://github.com/Yabu1212/portfolio',
            'live_url': 'https://yabsirashambel.com',
            'features': [
                'Fully responsive design',
                'Dark/light mode toggle',
                'Project filtering system',
                'Contact form with validation',
                'SEO optimized',
                'Performance optimized'
            ],
            'date': '2024-03-10'
        },
        {
            'id': 4,
            'slug': 'data-visualization-dashboard',
            'title': 'Data Visualization Dashboard',
            'short_description': 'Interactive dashboard for visualizing and analyzing complex datasets',
            'description': 'An interactive web-based dashboard for visualizing complex datasets with multiple chart types, filters, and real-time updates. Built for data analysts to explore and understand data patterns.',
            'technologies': ['Python', 'Flask', 'Plotly', 'D3.js', 'Pandas', 'NumPy'],
            'category': 'data',
            'image_url': '/static/images/projects/project4.jpg',
            'github_url': 'https://github.com/Yabu1212/data-dashboard',
            'live_url': 'https://dashboard.example.com',
            'features': [
                'Multiple chart types (line, bar, pie, scatter)',
                'Real-time data updates',
                'Interactive filtering',
                'Export to CSV/PDF',
                'User dashboard customization'
            ],
            'date': '2024-01-30'
        },
        {
            'id': 5,
            'slug': 'task-management-api',
            'title': 'Task Management API',
            'short_description': 'A REST API for task management with team collaboration features',
            'description': 'A comprehensive task management API with features for creating, assigning, and tracking tasks. Includes team collaboration, notifications, and progress tracking.',
            'technologies': ['Python', 'Flask', 'MongoDB', 'Celery', 'Redis', 'WebSocket'],
            'category': 'api',
            'image_url': '/static/images/projects/project5.jpg',
            'github_url': 'https://github.com/Yabu1212/task-management-api',
            'live_url': 'https://tasks-api.example.com',
            'features': [
                'Task creation and assignment',
                'Real-time notifications',
                'Team collaboration',
                'Progress tracking',
                'File attachments',
                'Due date reminders'
            ],
            'date': '2024-02-15'
        },
        {
            'id': 6,
            'slug': 'weather-forecast-app',
            'title': 'Weather Forecast Application',
            'short_description': 'Real-time weather forecasting application with multiple data sources',
            'description': 'A weather application that provides real-time forecasts using multiple weather APIs. Features include location-based forecasts, weather alerts, and historical data analysis.',
            'technologies': ['Python', 'Flask', 'OpenWeather API', 'Leaflet.js', 'Bootstrap', 'SQLite'],
            'category': 'web',
            'image_url': '/static/images/projects/project6.jpg',
            'github_url': 'https://github.com/Yabu1212/weather-app',
            'live_url': 'https://weather.example.com',
            'features': [
                'Real-time weather data',
                '7-day forecasts',
                'Weather alerts',
                'Location detection',
                'Multiple data sources',
                'Mobile responsive'
            ],
            'date': '2024-03-05'
        }
    ]
    return projects_data

# Load contact messages
def load_contact_messages():
    if os.path.exists('contact_messages.json'):
        with open('contact_messages.json', 'r') as f:
            return json.load(f)
    return []

# Save contact message
def save_contact_message(name, email, message):
    messages = load_contact_messages()
    messages.append({
        'name': name,
        'email': email,
        'message': message,
        'timestamp': datetime.now().isoformat()
    })
    with open('contact_messages.json', 'w') as f:
        json.dump(messages, f, indent=2)

# Routes
@app.route('/')
def home():
    projects = load_projects()
    featured_projects = [p for p in projects if p['id'] in [1, 2, 3]]  # Featured projects
    return render_template('index.html', 
                         projects=projects[:3],  # Show only 3 on home page
                         featured_projects=featured_projects)

@app.route('/about')
def about():
    skills = [
        {
            'category': 'Backend Development',
            'icon': 'fab fa-python',
            'skills': [
                {'name': 'Python', 'level': 95},
                {'name': 'Flask', 'level': 90},
                {'name': 'FastAPI', 'level': 85},
                {'name': 'SQL Databases', 'level': 88}
            ]
        },
        {
            'category': 'Frontend Development',
            'icon': 'fas fa-code',
            'skills': [
                {'name': 'HTML/CSS', 'level': 92},
                {'name': 'JavaScript', 'level': 88},
                {'name': 'React.js', 'level': 85},
                {'name': 'Responsive Design', 'level': 90}
            ]
        },
        {
            'category': 'Tools & Others',
            'icon': 'fas fa-tools',
            'skills': [
                {'name': 'Git & GitHub', 'level': 92},
                {'name': 'Docker', 'level': 85},
                {'name': 'CI/CD', 'level': 82},
                {'name': 'AWS Basics', 'level': 80}
            ]
        }
    ]
    
    experiences = [
        {
            'title': 'Python Developer Intern',
            'company': 'Tech Solutions Inc.',
            'period': 'Jun 2023 - Present',
            'description': 'Developing and maintaining Flask applications, implementing REST APIs, and collaborating with frontend developers.'
        },
        {
            'title': 'Freelance Web Developer',
            'company': 'Self-Employed',
            'period': 'Jan 2022 - May 2023',
            'description': 'Built custom web applications for small businesses using Python, Flask, and modern frontend technologies.'
        }
    ]
    
    return render_template('about.html', skills=skills, experiences=experiences)

@app.route('/projects')
def projects():
    projects = load_projects()
    categories = list(set([p['category'] for p in projects]))
    return render_template('projects.html', projects=projects, categories=categories)

@app.route('/project/<int:project_id>')
def project_detail(project_id):
    projects = load_projects()
    project = next((p for p in projects if p['id'] == project_id), None)
    
    if not project:
        return render_template('errors/404.html'), 404
    
    # Get related projects (same category, excluding current)
    related_projects = [p for p in projects if p['category'] == project['category'] and p['id'] != project_id][:3]
    
    return render_template('project_detail.html', project=project, related_projects=related_projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        
        # Basic validation
        if not name or not email or not message:
            flash('Please fill in all fields.', 'error')
            return render_template('contact.html')
        
        if '@' not in email or '.' not in email:
            flash('Please enter a valid email address.', 'error')
            return render_template('contact.html')
        
        # Save message
        save_contact_message(name, email, message)
        
        flash('Thank you for your message! I will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.route('/api/subscribe', methods=['POST'])
def subscribe():
    data = request.json
    email = data.get('email', '').strip()
    
    if not email or '@' not in email:
        return jsonify({'success': False, 'message': 'Invalid email address'}), 400
    
    # Here you would typically save to a database
    # For now, just log it
    print(f'New subscription: {email}')
    
    return jsonify({'success': True, 'message': 'Successfully subscribed!'})

# Debug route to check if graduation photo exists
@app.route('/debug/check-photo')
def check_photo():
    photo_path = 'static/images/graduation-photo.jpg'
    exists = os.path.exists(photo_path)
    
    if exists:
        # Get file info
        file_stats = os.stat(photo_path)
        return jsonify({
            'exists': True,
            'path': photo_path,
            'size': file_stats.st_size,
            'last_modified': datetime.fromtimestamp(file_stats.st_mtime).isoformat()
        })
    else:
        # Check what files are in the images folder
        images_dir = 'static/images'
        if os.path.exists(images_dir):
            files = os.listdir(images_dir)
        else:
            files = 'Directory does not exist'
        
        return jsonify({
            'exists': False,
            'path': photo_path,
            'images_directory': images_dir,
            'files_in_images': files
        })

# Create test image if needed
@app.route('/debug/create-test-photo')
def create_test_photo():
    try:
        from PIL import Image
        # Create a simple blue test image
        img = Image.new('RGB', (400, 400), color=(37, 99, 235))
        
        # Ensure directory exists
        os.makedirs('static/images', exist_ok=True)
        
        img.save('static/images/test-photo.jpg')
        return jsonify({'success': True, 'message': 'Test photo created at static/images/test-photo.jpg'})
    except ImportError:
        return jsonify({'success': False, 'message': 'PIL/Pillow not installed. Install with: pip install Pillow'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('errors/500.html'), 500

# API endpoints (optional)
@app.route('/api/projects')
def api_projects():
    projects = load_projects()
    return jsonify(projects)

@app.route('/api/projects/<int:project_id>')
def api_project_detail(project_id):
    projects = load_projects()
    project = next((p for p in projects if p['id'] == project_id), None)
    
    if not project:
        return jsonify({'error': 'Project not found'}), 404
    
    return jsonify(project)

# Sitemap (for SEO)
@app.route('/sitemap.xml')
def sitemap():
    pages = []
    base_url = 'https://yabsirashambel.com'  # Change to your actual domain
    
    # Add static pages
    for rule in app.url_map.iter_rules():
        if 'GET' in rule.methods and len(rule.arguments) == 0:
            if rule.endpoint not in ['static', 'sitemap']:
                pages.append(base_url + rule.rule)
    
    # Add project pages
    projects = load_projects()
    for project in projects:
        pages.append(f"{base_url}/project/{project['id']}")
    
    return render_template('sitemap.xml', pages=pages), {'Content-Type': 'application/xml'}

# Initialize folder structure
def init_project_structure():
    folders = ['static/images', 'static/css', 'static/js', 'templates', 'templates/errors']
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"Created folder: {folder}")
    
    # Create placeholder contact messages file if it doesn't exist
    if not os.path.exists('contact_messages.json'):
        with open('contact_messages.json', 'w') as f:
            json.dump([], f, indent=2)
        print("Created contact_messages.json")

if __name__ == '__main__':
    # Initialize folder structure
    init_project_structure()
    
    # Run the app
    app.run(debug=True, port=8080)