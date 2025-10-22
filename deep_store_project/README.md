Deep Store - Django Grocery Inventory App
========================================
Files included:
- manage.py
- deep_store/ (Django project)
- inventory/ (app)
- templates/ and static/ assets
How to run:
  1. python -m venv venv
  2. source venv/bin/activate  (or venv\Scripts\activate on Windows)
  3. pip install -r requirements.txt
  4. python manage.py migrate
  5. python manage.py runserver
CSV format for bulk upload: name,price,unit
