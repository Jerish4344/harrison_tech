# Production Deployment Guide - HarrisoN Tech

## Pre-Deployment Checklist

### 1. Security Updates

#### settings.py Changes:
```python
# Change secret key
SECRET_KEY = 'your-new-super-secret-key-here'

# Disable debug
DEBUG = False

# Set allowed hosts
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com', 'your-ip-address']

# Add security settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

### 2. Environment Variables

Create `.env` file:
```env
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DB_NAME=web_db
DB_USER=your_db_user
DB_PASSWORD=your_secure_password
DB_HOST=localhost
DB_PORT=3306

# Email (Optional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-email-password
```

Update settings.py to use environment variables:
```python
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY')
DEBUG = os.getenv('DEBUG', 'False') == 'True'
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '').split(',')

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST'),
        'PORT': os.getenv('DB_PORT'),
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
            'charset': 'utf8mb4',
        },
    }
}
```

Install python-dotenv:
```bash
pip install python-dotenv
```

### 3. Static Files Configuration

Update settings.py:
```python
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

Collect static files:
```bash
python manage.py collectstatic
```

---

## Deployment Options

### Option 1: Traditional Linux Server (Ubuntu)

#### 1. Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3 python3-pip python3-venv -y

# Install MySQL
sudo apt install mysql-server -y

# Install Nginx
sudo apt install nginx -y

# Install other dependencies
sudo apt install libmysqlclient-dev -y
```

#### 2. Setup MySQL

```bash
sudo mysql
```

```sql
CREATE DATABASE web_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'harrisontech'@'localhost' IDENTIFIED BY 'your-secure-password';
GRANT ALL PRIVILEGES ON web_db.* TO 'harrisontech'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

#### 3. Deploy Application

```bash
# Create directory
sudo mkdir -p /var/www/harrisontech
cd /var/www/harrisontech

# Upload your project files
# (Use scp, rsync, or git clone)

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn

# Run migrations
python manage.py migrate
python manage.py collectstatic --noinput

# Create superuser
python manage.py createsuperuser
```

#### 4. Gunicorn Setup

Create gunicorn systemd service:
```bash
sudo nano /etc/systemd/system/harrisontech.service
```

Add:
```ini
[Unit]
Description=HarrisoN Tech Gunicorn daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/harrisontech
ExecStart=/var/www/harrisontech/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/var/www/harrisontech/harrisontech.sock \
    harrison_tech.wsgi:application

[Install]
WantedBy=multi-user.target
```

Start service:
```bash
sudo systemctl start harrisontech
sudo systemctl enable harrisontech
sudo systemctl status harrisontech
```

#### 5. Nginx Configuration

Create Nginx config:
```bash
sudo nano /etc/nginx/sites-available/harrisontech
```

Add:
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        alias /var/www/harrisontech/staticfiles/;
    }
    
    location /media/ {
        alias /var/www/harrisontech/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/harrisontech/harrisontech.sock;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/harrisontech /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 6. SSL Certificate (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

---

### Option 2: Docker Deployment

#### Dockerfile
```dockerfile
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    default-libmysqlclient-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "harrison_tech.wsgi:application"]
```

#### docker-compose.yml
```yaml
version: '3.8'

services:
  db:
    image: mysql:8.0
    volumes:
      - mysql_data:/var/lib/mysql
    environment:
      MYSQL_DATABASE: web_db
      MYSQL_ROOT_PASSWORD: your-password
    ports:
      - "3306:3306"

  web:
    build: .
    command: gunicorn harrison_tech.wsgi:application --bind 0.0.0.0:8000
    volumes:
      - .:/app
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    ports:
      - "8000:8000"
    depends_on:
      - db
    environment:
      - DEBUG=False
      - SECRET_KEY=your-secret-key
      - DB_HOST=db
      - DB_NAME=web_db
      - DB_USER=root
      - DB_PASSWORD=your-password

  nginx:
    image: nginx:latest
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    ports:
      - "80:80"
      - "443:443"
    depends_on:
      - web

volumes:
  mysql_data:
  static_volume:
  media_volume:
```

Deploy:
```bash
docker-compose up -d
```

---

### Option 3: Cloud Platforms

#### AWS Elastic Beanstalk

1. Install EB CLI:
```bash
pip install awsebcli
```

2. Initialize:
```bash
eb init -p python-3.11 harrison-tech
```

3. Create environment:
```bash
eb create harrison-tech-env
```

4. Deploy:
```bash
eb deploy
```

#### Heroku

1. Install Heroku CLI
2. Create Procfile:
```
web: gunicorn harrison_tech.wsgi
```

3. Create runtime.txt:
```
python-3.11.5
```

4. Deploy:
```bash
heroku create harrison-tech
git push heroku main
heroku run python manage.py migrate
```

#### DigitalOcean App Platform

1. Connect your GitHub repository
2. Set environment variables
3. Deploy automatically

---

## Post-Deployment

### 1. Database Backup

Create backup script:
```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
mysqldump -u username -p web_db > backup_$DATE.sql
```

### 2. Monitoring

- Set up error logging
- Monitor server resources
- Configure uptime monitoring
- Set up alerts

### 3. Performance

- Enable caching
- Optimize images
- Use CDN for static files
- Enable gzip compression

### 4. Maintenance

```bash
# Update application
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart harrisontech
```

---

## Testing Production Setup

Before going live:
- [ ] Test all pages
- [ ] Test forms (contact, newsletter)
- [ ] Test admin panel
- [ ] Test image uploads
- [ ] Test on mobile devices
- [ ] Check SSL certificate
- [ ] Test error pages (404, 500)
- [ ] Verify email functionality
- [ ] Check database backups
- [ ] Load testing

---

## Troubleshooting

### Static files not loading
```bash
python manage.py collectstatic --clear --noinput
sudo systemctl restart nginx
```

### Database connection error
- Check MySQL is running
- Verify credentials
- Check firewall rules

### 502 Bad Gateway
- Check Gunicorn is running
- Check socket file permissions
- Review error logs

### View logs
```bash
# Gunicorn logs
sudo journalctl -u harrisontech

# Nginx logs
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log
```

---

## Security Best Practices

1. Regular updates
2. Strong passwords
3. Firewall configuration
4. Regular backups
5. SSL/TLS encryption
6. Rate limiting
7. CSRF protection
8. SQL injection prevention
9. XSS protection
10. Regular security audits

---

## Support & Resources

- Django Deployment: https://docs.djangoproject.com/en/4.2/howto/deployment/
- Gunicorn Docs: https://docs.gunicorn.org/
- Nginx Docs: https://nginx.org/en/docs/
- Let's Encrypt: https://letsencrypt.org/

---

**Your HarrisoN Tech website is production-ready! 🚀**
