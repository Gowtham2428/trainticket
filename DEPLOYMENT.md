# PythonAnywhere Deployment Guide

This guide will help you deploy the Train Ticket Booking System on PythonAnywhere.

## Prerequisites

1. A PythonAnywhere account (Free tier or paid)
2. Your project code ready to upload
3. MySQL database access (Free tier includes MySQL)

## Step 1: Upload Your Project

### Option A: Using Git (Recommended)

1. Push your project to GitHub/GitLab/Bitbucket
2. In PythonAnywhere, open a Bash console
3. Clone your repository:
   ```bash
   cd ~
   git clone https://github.com/yourusername/trainticket.git
   cd trainticket
   ```

### Option B: Using Files Tab

1. Go to the **Files** tab in PythonAnywhere
2. Create a new directory: `trainticket`
3. Upload all project files (except `venv` folder)

## Step 2: Set Up Virtual Environment

1. Open a **Bash console** in PythonAnywhere
2. Navigate to your project:
   ```bash
   cd ~/trainticket
   ```
3. Create a virtual environment:
   ```bash
   python3.10 -m venv venv
   # or python3.9 -m venv venv (depending on available Python version)
   ```
4. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```
5. Install dependencies:
   ```bash
   pip install --user -r requirements.txt
   ```

## Step 3: Set Up MySQL Database

1. Go to the **Databases** tab in PythonAnywhere
2. Create a new MySQL database:
   - Database name: `trainticket_db` (or your preferred name)
   - Note down the username (usually your PythonAnywhere username)
   - Note down the database name
3. The password is shown on the Databases page

## Step 4: Configure Environment Variables

1. Go to the **Files** tab
2. Navigate to your project directory: `trainticket`
3. Create a `.env` file (or edit existing one):
   ```bash
   cd ~/trainticket
   nano .env
   ```
4. Add the following (replace with your actual values):
   ```
   SECRET_KEY=your-secret-key-here-generate-a-random-one
   DEBUG=False
   DB_NAME=yourusername$trainticket_db
   DB_USER=yourusername
   DB_PASSWORD=your-mysql-password
   DB_HOST=yourusername.mysql.pythonanywhere-services.com
   DB_PORT=3306
   PYTHONANYWHERE_USERNAME=yourusername
   ALLOWED_HOSTS=yourusername.pythonanywhere.com
   ```
   
   **Important Notes:**
   - `DB_NAME` format: `yourusername$database_name`
   - `DB_HOST` format: `yourusername.mysql.pythonanywhere-services.com`
   - Generate a strong `SECRET_KEY` (you can use: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`)

## Step 5: Run Migrations

1. In the Bash console (with venv activated):
   ```bash
   cd ~/trainticket
   source venv/bin/activate
   python manage.py makemigrations
   python manage.py migrate
   ```
2. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

## Step 6: Collect Static Files

1. In the Bash console:
   ```bash
   python manage.py collectstatic --noinput
   ```

## Step 7: Configure Web App

1. Go to the **Web** tab in PythonAnywhere
2. Click **Add a new web app**
3. Choose **Manual configuration**
4. Select Python version (3.10 or 3.9)
5. Click **Next**

### Configure WSGI File

1. Click on the WSGI configuration file link
2. Delete all existing content
3. Replace with:
   ```python
   import sys
   import os

   # Add your project directory to the path
   path = '/home/yourusername/trainticket'  # Change 'yourusername' to your username
   if path not in sys.path:
       sys.path.insert(0, path)

   # Set the Django settings module
   os.environ['DJANGO_SETTINGS_MODULE'] = 'trainticket.settings'

   # Import Django's WSGI handler
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
4. Save the file

### Configure Static Files

1. In the **Web** tab, scroll to **Static files** section
2. Add static file mapping:
   - **URL**: `/static/`
   - **Directory**: `/home/yourusername/trainticket/staticfiles`

## Step 8: Reload Web App

1. Go to the **Web** tab
2. Click the green **Reload** button
3. Your app should now be live at: `https://yourusername.pythonanywhere.com`

## Step 9: Test Your Application

1. Visit: `https://yourusername.pythonanywhere.com`
2. Test the following:
   - Home page loads
   - User registration
   - User login
   - Train search
   - Booking functionality

## Troubleshooting

### Error: "No module named 'trainticket'"

**Solution:** Check that the path in your WSGI file is correct and matches your project location.

### Error: "Table doesn't exist"

**Solution:** Run migrations:
```bash
cd ~/trainticket
source venv/bin/activate
python manage.py migrate
```

### Static files not loading

**Solution:**
1. Run `python manage.py collectstatic`
2. Check static files mapping in Web tab
3. Ensure `STATIC_ROOT` is set correctly in settings.py

### Database connection error

**Solution:**
1. Verify database credentials in `.env`
2. Check database name format: `yourusername$database_name`
3. Ensure MySQL is running (check Databases tab)

### 500 Internal Server Error

**Solution:**
1. Check error logs in the **Web** tab → **Error log**
2. Check that `DEBUG=False` in production
3. Verify all environment variables are set correctly

### CORS errors

**Solution:**
1. Update `CORS_ALLOWED_ORIGINS` in settings.py
2. Ensure `PYTHONANYWHERE_USERNAME` is set in `.env`

## Updating Your Application

1. Pull latest changes (if using Git):
   ```bash
   cd ~/trainticket
   git pull
   ```
2. Activate virtual environment and install new dependencies:
   ```bash
   source venv/bin/activate
   pip install --user -r requirements.txt
   ```
3. Run migrations if needed:
   ```bash
   python manage.py migrate
   ```
4. Collect static files:
   ```bash
   python manage.py collectstatic --noinput
   ```
5. Reload web app in the **Web** tab

## Scheduled Tasks (Optional)

If you need to run periodic tasks:

1. Go to **Tasks** tab
2. Create a scheduled task
3. Example: Daily database cleanup
   ```bash
   /home/yourusername/trainticket/venv/bin/python /home/yourusername/trainticket/manage.py your_command
   ```

## Security Checklist

- [ ] `DEBUG=False` in production
- [ ] Strong `SECRET_KEY` set
- [ ] `ALLOWED_HOSTS` configured correctly
- [ ] Database credentials secure
- [ ] CORS settings configured for production
- [ ] Static files properly served
- [ ] HTTPS enabled (automatic on PythonAnywhere)

## Free Tier Limitations

- **CPU time**: Limited CPU time per day
- **Storage**: 512 MB disk space
- **Traffic**: Limited bandwidth
- **MySQL**: 1 database, limited size
- **HTTPS**: Supported
- **Custom domains**: Not available on free tier

## Paid Tier Benefits

- More CPU time
- More storage
- Custom domains
- More databases
- Better performance

## Support

- PythonAnywhere Help: https://help.pythonanywhere.com/
- Django Deployment: https://docs.djangoproject.com/en/4.2/howto/deployment/

---

**Your app URL:** `https://yourusername.pythonanywhere.com`

