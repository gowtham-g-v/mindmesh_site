# MINDMESH'26 Publicity Dashboard (Django)

Shared team dashboard — data is stored in the server database, so it appears
the same on ALL devices, for everyone, all the time.

## Deploy on PythonAnywhere (free plan, ~512 MB storage)

1. Sign up free at pythonanywhere.com. Your site will be
   https://USERNAME.pythonanywhere.com (pick your username accordingly).

2. Get the code onto the server. Easiest: push this folder to a GitHub repo,
   then open a Bash console on PythonAnywhere and run:

       git clone https://github.com/YOURNAME/YOURREPO.git mindmesh_site

   (Or upload the zip via the Files tab and `unzip` it.)

3. Still in the Bash console:

       pip3 install --user django
       cd ~/mindmesh_site
       python3 manage.py migrate
       python3 manage.py createsuperuser        # your admin login
       python3 manage.py collectstatic --noinput

4. Web tab -> "Add a new web app" -> Manual configuration -> Python 3.x

5. In the Code section:
   - Source code: /home/USERNAME/mindmesh_site
   - Click the WSGI configuration file link, delete its contents, paste:

         import os, sys
         sys.path.insert(0, '/home/USERNAME/mindmesh_site')
         os.environ['DJANGO_SETTINGS_MODULE'] = 'mindmesh_site.settings'
         from django.core.wsgi import get_wsgi_application
         application = get_wsgi_application()

6. Static files section -> add one mapping:
   - URL: /static/
   - Directory: /home/USERNAME/mindmesh_site/staticfiles

7. Click the green Reload button, then open
   https://USERNAME.pythonanywhere.com — the dashboard is live.

## What you get

- One shared database: every phone/laptop sees the same colleges instantly
  (each open dashboard also re-syncs itself every 20 seconds)
- /admin/ — Django admin to view, edit, filter, and search colleges
  (login with the superuser you created)
- The data lives in db.sqlite3 on the server. Download it any time from the
  Files tab as a backup, or use the dashboard's Export CSV button.

## Free-tier note

Log in to PythonAnywhere once every 3 months and press
"Run until 3 months from today" on the Web tab so the site stays up.
