#!/bin/bash
# Deployment script for PythonAnywhere
# Run this in your PythonAnywhere Bash console

echo "Starting deployment..."

# Activate virtual environment
source venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install --user -r requirements.txt

# Run migrations
echo "Running migrations..."
python manage.py migrate

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Create superuser if needed (uncomment if needed)
# python manage.py createsuperuser

echo "Deployment complete!"
echo "Don't forget to:"
echo "1. Update your .env file with correct database credentials"
echo "2. Update WSGI file with correct path"
echo "3. Configure static files mapping in Web tab"
echo "4. Reload your web app"

