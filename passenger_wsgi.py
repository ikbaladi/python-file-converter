import sys
import os

# Add your project directory to the sys.path
project_home = os.path.dirname(__file__)
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment to production
os.environ['FLASK_ENV'] = 'production'

# Import your application
from app import create_app

# Create application instance
application = create_app('production')

# For Passenger WSGI
if __name__ == '__main__':
    application.run()