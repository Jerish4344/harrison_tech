# HarrisoN Tech - Modern Tech Company Website

A stunning, premium website built with Django and advanced frontend technologies featuring modern UI/UX, animations, and full responsiveness.

## 🚀 Features

- **Premium Modern Design**: Glassmorphism effects, gradient designs, and smooth animations
- **Fully Responsive**: Mobile-first approach ensuring perfect display on all devices
- **Advanced Animations**: AOS (Animate On Scroll) library integration for smooth transitions
- **Django Backend**: Robust backend with MySQL database
- **Admin Panel**: Full-featured Django admin for easy content management
- **Dynamic Content**: Services, Projects, Testimonials, Team Members, and more
- **Contact Form**: Functional contact form with database storage
- **Newsletter**: Newsletter subscription system
- **SEO Optimized**: Clean URLs and meta tags for better search engine visibility

## 🛠️ Technologies Used

### Backend
- Django 4.2.7
- MySQL Database
- Python 3.8+

### Frontend
- HTML5
- CSS3 (Advanced animations, Flexbox, Grid)
- JavaScript (ES6+)
- AOS Animation Library
- Font Awesome Icons
- Google Fonts (Inter & Space Grotesk)

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- MySQL Server
- pip (Python package manager)

## 🔧 Installation & Setup

### 1. Clone or Navigate to the Project
```bash
cd harrison_tech
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# venv\Scripts\activate    # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Create MySQL Database
Login to MySQL and create the database:
```sql
CREATE DATABASE web_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

The database credentials are already configured in `settings.py`:
- Database: `web_db`
- Host: `localhost`
- User: `root`
- Password: `root@2001`

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 7. Create Media Directories
```bash
mkdir -p media/services media/team media/testimonials media/projects media/company
```

### 8. Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to view the website!

## 🎨 Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/`

You can manage:
- **Services**: Add/edit services offered
- **Team Members**: Manage team profiles
- **Testimonials**: Customer reviews and ratings
- **Projects**: Portfolio items
- **Contact Messages**: View form submissions
- **Newsletter**: Manage subscribers
- **Company Info**: Update company details and social links
- **Statistics**: Homepage statistics counters

## 📁 Project Structure

```
harrison_tech/
├── harrison_tech/          # Project settings
│   ├── settings.py        # Django settings (MySQL config)
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py           # WSGI configuration
├── website/               # Main application
│   ├── models.py         # Database models
│   ├── views.py          # View functions
│   ├── urls.py           # App URLs
│   └── admin.py          # Admin configuration
├── templates/             # HTML templates
│   ├── base.html         # Base template
│   ├── home.html         # Homepage
│   ├── about.html        # About page
│   ├── services.html     # Services page
│   ├── projects.html     # Projects page
│   └── contact.html      # Contact page
├── static/                # Static files
│   ├── css/
│   │   └── style.css     # Main stylesheet (Advanced CSS)
│   └── js/
│       └── main.js       # JavaScript functionality
├── media/                 # User uploaded files
├── manage.py             # Django management script
└── requirements.txt      # Python dependencies
```

## 🎯 Key Features Explained

### Modern UI/UX
- **Glassmorphism**: Semi-transparent cards with backdrop blur
- **Gradient Designs**: Dynamic gradient backgrounds and buttons
- **Smooth Animations**: Scroll-triggered animations throughout
- **Interactive Elements**: Hover effects and transitions
- **Premium Typography**: Google Fonts (Inter & Space Grotesk)

### Color Palette
Inspired by top tech brands:
- Primary: Purple gradients (#667eea to #764ba2)
- Accent: Blue gradients (#4facfe to #00f2fe)
- Success: Green gradients (#43e97b to #38f9d7)
- Background: Dark theme (#0f0f1e, #1a1a2e)

### Responsive Design
- Mobile-first approach
- Breakpoints: 480px, 768px, 1024px
- Flexible grid layouts
- Touch-friendly navigation

## 📝 Adding Content

### Through Admin Panel
1. Login to admin panel
2. Navigate to the model you want to edit
3. Click "Add" to create new entries
4. Upload images where applicable
5. Save changes

### Adding Images
Upload your company logo and images through:
- `/media/company/` - Company logo
- `/media/services/` - Service images
- `/media/team/` - Team member photos
- `/media/projects/` - Project screenshots
- `/media/testimonials/` - Client photos

## 🔒 Security Notes

**IMPORTANT**: Before deploying to production:

1. Change `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Update `ALLOWED_HOSTS`
4. Use environment variables for sensitive data
5. Change database credentials
6. Enable HTTPS
7. Configure proper static file serving

## 🚀 Deployment

For production deployment:

1. Collect static files:
```bash
python manage.py collectstatic
```

2. Use a production WSGI server (Gunicorn, uWSGI)
3. Configure Nginx/Apache as reverse proxy
4. Set up SSL certificate
5. Use environment variables for secrets

## 📱 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## 🎨 Customization

### Colors
Edit CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    /* ... more variables */
}
```

### Fonts
Change fonts in `templates/base.html`:
```html
<link href="https://fonts.googleapis.com/css2?family=YourFont..." rel="stylesheet">
```

### Logo
Replace logo through admin panel or update template in `templates/base.html`

## 🐛 Troubleshooting

### MySQL Connection Error
- Ensure MySQL server is running
- Verify database credentials in `settings.py`
- Check if database `web_db` exists

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Migration Issues
```bash
python manage.py makemigrations --empty website
python manage.py migrate
```

## 📧 Support

For issues or questions, contact through the website's contact form or admin panel.

## 📄 License

This project is created for HarrisoN Tech. All rights reserved.

## 🙏 Acknowledgments

- Django Framework
- AOS Animation Library
- Font Awesome
- Google Fonts
- Inspiration from leading tech companies

---

**Built with ❤️ for HarrisoN Tech**

*Last Updated: November 2025*
