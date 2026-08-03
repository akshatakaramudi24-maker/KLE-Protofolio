from flask import Blueprint, render_template

main_blueprint = Blueprint('main', __name__)

@main_blueprint.route('/')
def home():
    return render_template('home.html', active_page='home')

@main_blueprint.route('/about')
def about():
    return render_template('about.html', active_page='about')

@main_blueprint.route('/projects')
def projects():
    # Mock data for projects
    project_list = [
        {
            'title': 'AI-Powered Resume Screener',
            'description': 'A Machine Learning application that parses PDF resumes and matches them to job descriptions, returning a suitability score and suggested improvements.',
            'tech': ['Python', 'Spacy', 'Flask', 'NLTK'],
            'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?w=500&auto=format&fit=crop&q=60',
            'link': '#'
        },
        {
            'title': 'E-Commerce Microservices platform',
            'description': 'A scalable containerized e-commerce system built on top of Flask and Docker, featuring Stripe integration, user management, and email notifications.',
            'tech': ['Flask', 'Docker', 'PostgreSQL', 'Redis'],
            'image': 'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=500&auto=format&fit=crop&q=60',
            'link': '#'
        },
        {
            'title': 'Smart Attendance Management',
            'description': 'An IoT and computer vision based attendance tracker using face recognition, storing records instantly in a real-time cloud database.',
            'tech': ['OpenCV', 'Python', 'Firebase', 'SQLite'],
            'image': 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=500&auto=format&fit=crop&q=60',
            'link': '#'
        }
    ]
    return render_template('projects.html', active_page='projects', projects=project_list)

@main_blueprint.route('/certifications')
def certifications():
    certification_list = [
        {
            'title': 'AWS Certified Solutions Architect – Associate',
            'issuer': 'Amazon Web Services (AWS)',
            'date': 'Jan 2026',
            'credential_id': 'AWS-ASA-99482',
            'link': '#'
        },
        {
            'title': 'Google Professional Data Engineer',
            'issuer': 'Google Cloud (GCP)',
            'date': 'Oct 2025',
            'credential_id': 'GCP-PDE-12845',
            'link': '#'
        },
        {
            'title': 'Python Developer Professional Certification',
            'issuer': 'Python Institute',
            'date': 'Jun 2025',
            'credential_id': 'PY-DEV-88402',
            'link': '#'
        }
    ]
    return render_template('certifications.html', active_page='certifications', certifications=certification_list)

@main_blueprint.route('/skills')
def skills():
    skills_categories = {
        'Languages': [
            {'name': 'Python', 'level': 90},
            {'name': 'SQL', 'level': 85},
            {'name': 'HTML5 / CSS3', 'level': 95},
            {'name': 'JavaScript (ES6)', 'level': 80}
        ],
        'Frameworks & Libraries': [
            {'name': 'Flask', 'level': 88},
            {'name': 'Django', 'level': 75},
            {'name': 'React.js', 'level': 70},
            {'name': 'Bootstrap / Tailwind', 'level': 90}
        ],
        'Databases & DevOps': [
            {'name': 'SQLite / PostgreSQL', 'level': 85},
            {'name': 'Git & Version Control', 'level': 92},
            {'name': 'Docker', 'level': 78},
            {'name': 'RESTful APIs', 'level': 90}
        ]
    }
    return render_template('skills.html', active_page='skills', categories=skills_categories)

@main_blueprint.route('/achievements')
def achievements():
    achievement_list = [
        {
            'year': '2026',
            'title': '1st Place Winner - Bangalore Hackathon',
            'description': 'Led a team of 4 developers to build a smart decentralized application for local green energy distribution networks, competing against 50+ regional teams.'
        },
        {
            'year': '2025',
            'title': 'Outstanding Performance Award',
            'description': 'Awarded for developing a automated data pipeline that optimized testing runtime by over 40% and improved team velocity.'
        },
        {
            'year': '2024',
            'title': 'Open Source Contributor',
            'description': 'Successfully contributed several key features to python microservice framework packages and libraries, enhancing logging and performance metrics.'
        }
    ]
    return render_template('achievements.html', active_page='achievements', achievements=achievement_list)

@main_blueprint.route('/contact')
def contact():
    return render_template('contact.html', active_page='contact')
