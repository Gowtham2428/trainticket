# PythonAnywhere Quick Start Guide

## Quick Deployment Steps

### 1. Upload Project
```bash
# In PythonAnywhere Bash console
cd ~
git clone https://github.com/yourusername/trainticket.git
# OR upload via Files tab
```

### 2. Setup Environment
```bash
cd ~/trainticket
python3.10 -m venv venv
source venv/bin/activate
pip install --user -r requirements.txt
```

### 3. Configure Database
- Go to **Databases** tab
- Create MySQL database
- Note: Database name format = `yourusername$trainticket_db`

### 4. Create .env File
```bash
cd ~/trainticket
nano .env
```

Add:
```
SECRET_KEY=your-secret-key
DEBUG=False
DB_NAME=yourusername$trainticket_db
DB_USER=yourusername
DB_PASSWORD=your-mysql-password
DB_HOST=yourusername.mysql.pythonanywhere-services.com
DB_PORT=3306
PYTHONANYWHERE_USERNAME=yourusername
ALLOWED_HOSTS=yourusername.pythonanywhere.com
```

### 5. Run Migrations
```bash
source venv/bin/activate
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### 6. Configure Web App

**WSGI File** (replace `yourusername`):
```python
import sys
import os
path = '/home/yourusername/trainticket'
if path not in sys.path:
    sys.path.insert(0, path)
os.environ['DJANGO_SETTINGS_MODULE'] = 'trainticket.settings'
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

**Static Files Mapping:**
- URL: `/static/`
- Directory: `/home/yourusername/trainticket/staticfiles`

### 7. Reload Web App
- Go to **Web** tab
- Click **Reload** button

### 8. Access Your App
Visit: `https://yourusername.pythonanywhere.com`

## Common Commands

```bash
# Activate venv
source venv/bin/activate

# Update code
git pull  # if using Git
pip install --user -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Create superuser
python manage.py createsuperuser
```

## Important Notes

1. **Database Name Format**: `yourusername$database_name`
2. **Database Host**: `yourusername.mysql.pythonanywhere-services.com`
3. **Static Files**: Must run `collectstatic` and map in Web tab
4. **Environment Variables**: Set in `.env` file (not in code)
5. **DEBUG**: Must be `False` in production

## Troubleshooting

- **500 Error**: Check error log in Web tab
- **Static files not loading**: Run `collectstatic` and check mapping
- **Database error**: Verify credentials in `.env`
- **Module not found**: Check WSGI file path

For detailed instructions, see `DEPLOYMENT.md`

