# This file is for PythonAnywhere deployment
# Place this in your home directory or reference it in the Web app configuration

import sys
import os

# Add your project directory to the path
path = '/home/yourusername/trainticket'  # Change 'yourusername' to your PythonAnywhere username
if path not in sys.path:
    sys.path.insert(0, path)

# Set the Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'trainticket.settings'

# Import Django's WSGI handler
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

