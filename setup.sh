#!/bin/bash

# HarrisoN Tech - Quick Setup Script
# This script automates the initial setup process

echo "🚀 HarrisoN Tech - Website Setup"
echo "================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found"

# Check if MySQL is running
if ! command -v mysql &> /dev/null; then
    echo "⚠️  MySQL not found. Please ensure MySQL is installed and running."
    echo "   Database: web_db"
    echo "   Host: localhost"
    echo "   User: root"
    echo "   Password: root@2001"
    echo ""
fi

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create media directories
echo ""
echo "📁 Creating media directories..."
mkdir -p media/services
mkdir -p media/team
mkdir -p media/testimonials
mkdir -p media/projects
mkdir -p media/company

# Run migrations
echo ""
echo "🔄 Running database migrations..."
python manage.py makemigrations
python manage.py migrate

# Populate sample data
echo ""
echo "📊 Populating sample data..."
python manage.py shell < populate_sample_data.py

# Create superuser
echo ""
echo "👤 Create admin account"
echo "========================"
python manage.py createsuperuser

# Collect static files
echo ""
echo "📦 Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "✅ Setup completed successfully!"
echo ""
echo "🎉 Next steps:"
echo "   1. Start the server: python manage.py runserver"
echo "   2. Visit: http://127.0.0.1:8000/"
echo "   3. Admin panel: http://127.0.0.1:8000/admin/"
echo ""
echo "📝 Don't forget to:"
echo "   - Upload your company logo"
echo "   - Add images for services, team, and projects"
echo "   - Customize content in the admin panel"
echo ""
echo "Happy coding! 🚀"
