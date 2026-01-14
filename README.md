# HabotConnect Employee API
# A RESTful API built with Django and Django REST Framework (DRF) to manage employee records # with secure JWT authentication.


## 1. Setup
- Create environment: `python -m venv venv`
- Activate: `source venv/bin/activate` (or `venv\Scripts\activate`)
- Install: `pip install -r requirements.txt`
- Database: `python manage.py migrate`


## 2. Accessing the API
1. Create a user: `python manage.py createsuperuser`
2. Get your Token: POST your username/password to `/api/token/`
3. Use the `access` string in your Postman Authorization header.

## 3. Endpoints
- **List Employees**: `GET /api/employees/` (Paginated by 10)
- **Search**: `GET /api/employees/?department=Engineering`
- **Create**: `POST /api/employees/` (Returns 400 if email exists)
- **Delete**: `DELETE /api/employees/{id}/` (Returns 204)

## 4. Testing
Run the automated test suite to verify requirements:
`python manage.py test employees`
