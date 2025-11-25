"""
Sample data script to populate the database with initial content.
Run this after migrations: python manage.py shell < populate_sample_data.py
"""

from website.models import (
    Service, TeamMember, Testimonial, Project,
    CompanyInfo, Statistic
)

print("Populating database with sample data...")

# Company Information
company, created = CompanyInfo.objects.get_or_create(
    id=1,
    defaults={
        'company_name': 'HarrisoN Tech',
        'tagline': 'Innovative Technology Solutions for Modern Business',
        'description': 'We are a leading technology company specializing in innovative digital solutions. Our team of experts delivers cutting-edge software, mobile applications, cloud infrastructure, and AI-powered systems that transform businesses and drive growth.',
        'email': 'info@harrisontech.com',
        'phone': '+1 (555) 123-4567',
        'address': '123 Tech Street, Silicon Valley, CA 94025',
        'facebook': 'https://facebook.com/harrisontech',
        'twitter': 'https://twitter.com/harrisontech',
        'linkedin': 'https://linkedin.com/company/harrisontech',
        'instagram': 'https://instagram.com/harrisontech',
        'github': 'https://github.com/harrisontech',
    }
)
print(f"✓ Company info {'created' if created else 'already exists'}")

# Statistics
stats_data = [
    {'title': 'Projects Completed', 'value': '500', 'suffix': '+', 'icon': 'fas fa-check-circle', 'order': 1},
    {'title': 'Happy Clients', 'value': '250', 'suffix': '+', 'icon': 'fas fa-users', 'order': 2},
    {'title': 'Years Experience', 'value': '10', 'suffix': '+', 'icon': 'fas fa-award', 'order': 3},
    {'title': 'Team Members', 'value': '50', 'suffix': '+', 'icon': 'fas fa-user-friends', 'order': 4},
]

for stat_data in stats_data:
    stat, created = Statistic.objects.get_or_create(
        title=stat_data['title'],
        defaults=stat_data
    )
    if created:
        print(f"✓ Created statistic: {stat.title}")

# Services
services_data = [
    {
        'title': 'Web Development',
        'description': 'Custom web applications built with modern frameworks and technologies. We create responsive, scalable, and high-performance websites that deliver exceptional user experiences.',
        'icon': 'fas fa-code',
        'order': 1,
    },
    {
        'title': 'Mobile App Development',
        'description': 'Native and cross-platform mobile applications for iOS and Android. We build intuitive, feature-rich apps that engage users and drive business growth.',
        'icon': 'fas fa-mobile-alt',
        'order': 2,
    },
    {
        'title': 'Cloud Solutions',
        'description': 'Scalable cloud infrastructure and migration services. We help businesses leverage AWS, Azure, and Google Cloud for optimal performance and cost efficiency.',
        'icon': 'fas fa-cloud',
        'order': 3,
    },
    {
        'title': 'AI & Machine Learning',
        'description': 'Intelligent systems powered by artificial intelligence and machine learning. We develop predictive models, chatbots, and automation solutions.',
        'icon': 'fas fa-brain',
        'order': 4,
    },
    {
        'title': 'UI/UX Design',
        'description': 'Beautiful, user-centered designs that enhance engagement. Our designers create intuitive interfaces that users love and businesses benefit from.',
        'icon': 'fas fa-palette',
        'order': 5,
    },
    {
        'title': 'DevOps & Automation',
        'description': 'Streamlined development pipelines and infrastructure automation. We implement CI/CD, containerization, and monitoring for efficient operations.',
        'icon': 'fas fa-cogs',
        'order': 6,
    },
]

for service_data in services_data:
    service, created = Service.objects.get_or_create(
        title=service_data['title'],
        defaults=service_data
    )
    if created:
        print(f"✓ Created service: {service.title}")

# Team Members
team_data = [
    {
        'name': 'John Harrison',
        'position': 'CEO & Founder',
        'bio': 'Visionary leader with 15+ years of experience in technology and innovation. Passionate about building solutions that make a difference.',
        'order': 1,
    },
    {
        'name': 'Sarah Mitchell',
        'position': 'CTO',
        'bio': 'Technical expert specializing in cloud architecture and scalable systems. Leading our engineering team to excellence.',
        'order': 2,
    },
    {
        'name': 'Michael Chen',
        'position': 'Lead Developer',
        'bio': 'Full-stack developer with expertise in modern web technologies. Crafting elegant solutions to complex problems.',
        'order': 3,
    },
    {
        'name': 'Emily Rodriguez',
        'position': 'UI/UX Designer',
        'bio': 'Creative designer focused on user experience and visual excellence. Making technology beautiful and accessible.',
        'order': 4,
    },
]

for member_data in team_data:
    member, created = TeamMember.objects.get_or_create(
        name=member_data['name'],
        defaults=member_data
    )
    if created:
        print(f"✓ Created team member: {member.name}")

# Testimonials
testimonials_data = [
    {
        'client_name': 'David Thompson',
        'company': 'TechCorp Inc.',
        'position': 'CEO',
        'content': 'HarrisoN Tech transformed our business with their innovative solutions. The team is professional, responsive, and truly understands our needs. Highly recommended!',
        'rating': 5,
    },
    {
        'client_name': 'Lisa Anderson',
        'company': 'StartUp Ventures',
        'position': 'Founder',
        'content': 'Working with HarrisoN Tech was an absolute pleasure. They delivered our project on time and exceeded all expectations. The quality of work is outstanding.',
        'rating': 5,
    },
    {
        'client_name': 'Robert Kim',
        'company': 'Global Systems',
        'position': 'CTO',
        'content': 'The expertise and dedication of the HarrisoN Tech team is impressive. They helped us modernize our infrastructure and the results speak for themselves.',
        'rating': 5,
    },
]

for testimonial_data in testimonials_data:
    testimonial, created = Testimonial.objects.get_or_create(
        client_name=testimonial_data['client_name'],
        defaults=testimonial_data
    )
    if created:
        print(f"✓ Created testimonial from: {testimonial.client_name}")

# Projects
projects_data = [
    {
        'title': 'E-Commerce Platform',
        'description': 'A comprehensive e-commerce solution with advanced features including real-time inventory, payment processing, and analytics dashboard. Built for scalability and performance.',
        'category': 'Web Development',
        'technologies': 'Django, React, PostgreSQL, Redis, AWS',
        'client': 'RetailMax',
        'is_featured': True,
    },
    {
        'title': 'Healthcare Mobile App',
        'description': 'HIPAA-compliant mobile application connecting patients with healthcare providers. Features include appointment scheduling, telemedicine, and secure messaging.',
        'category': 'Mobile Apps',
        'technologies': 'React Native, Node.js, MongoDB, Socket.io',
        'client': 'HealthCare Plus',
        'is_featured': True,
    },
    {
        'title': 'Cloud Infrastructure Migration',
        'description': 'Complete migration of enterprise systems to AWS cloud with improved performance, reliability, and cost savings. Implemented auto-scaling and disaster recovery.',
        'category': 'Cloud Solutions',
        'technologies': 'AWS, Docker, Kubernetes, Terraform',
        'client': 'Enterprise Solutions Ltd',
        'is_featured': True,
    },
    {
        'title': 'AI-Powered Chatbot',
        'description': 'Intelligent customer service chatbot using natural language processing. Reduced support tickets by 60% while improving customer satisfaction.',
        'category': 'AI & ML',
        'technologies': 'Python, TensorFlow, NLP, FastAPI',
        'client': 'CustomerFirst Inc',
        'is_featured': True,
    },
]

for project_data in projects_data:
    project, created = Project.objects.get_or_create(
        title=project_data['title'],
        defaults=project_data
    )
    if created:
        print(f"✓ Created project: {project.title}")

print("\n✅ Sample data population completed successfully!")
print("\nNext steps:")
print("1. Login to admin panel: http://127.0.0.1:8000/admin/")
print("2. Upload images for services, team members, and projects")
print("3. Customize content as needed")
print("4. Add your company logo in Company Information")
