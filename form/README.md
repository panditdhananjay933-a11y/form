# Engineering Job Application Portal

A comprehensive Django-based web application for online engineering job applications. This project provides a modern, user-friendly interface for candidates to apply for engineering positions.

## Features

- **Comprehensive Application Form**: Collects all necessary information including:
  - Personal information (name, contact details, address)
  - Professional information (engineering field, experience, current position)
  - Education details (degree, university, GPA)
  - Skills and certifications
  - Cover letter and resume upload
  - Portfolio/GitHub links

- **Multiple Engineering Fields**: Supports various engineering specializations:
  - Civil Engineering
  - Mechanical Engineering
  - Electrical Engineering
  - Computer Engineering
  - Software Engineering
  - Chemical Engineering
  - Aerospace Engineering
  - Biomedical Engineering
  - Environmental Engineering
  - Industrial Engineering
  - And more...

- **Modern UI**: Beautiful, responsive design with:
  - Gradient backgrounds
  - Clean card-based layout
  - Bootstrap 5 styling
  - Mobile-friendly interface
  - Form validation and error handling

- **Admin Panel**: Django admin interface for managing applications

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Clone or navigate to the project directory**:
   ```bash
   cd form
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   - Main form: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
form/
├── manage.py
├── requirements.txt
├── README.md
├── jobportal/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── applications/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
├── templates/
│   ├── base.html
│   └── applications/
│       ├── job_application_form.html
│       ├── application_success.html
│       └── application_list.html
├── media/
│   └── resumes/  (created automatically when files are uploaded)
└── db.sqlite3  (created after running migrations)
```

## Usage

### For Applicants

1. Navigate to the home page (http://127.0.0.1:8000/)
2. Fill out the comprehensive application form
3. Upload your resume (optional but recommended)
4. Submit the application
5. Receive a confirmation with your application ID

### For Administrators

1. Access the admin panel at http://127.0.0.1:8000/admin/
2. Log in with your superuser credentials
3. View, filter, and manage all job applications
4. Update application status (Pending, Under Review, Shortlisted, Rejected, Accepted)

## Form Fields

### Required Fields
- First Name
- Last Name
- Email Address
- Phone Number
- Date of Birth
- Address (Street, City, State, ZIP Code)
- Engineering Field
- Years of Experience
- Available Start Date
- Highest Degree
- University
- Graduation Year
- Technical Skills
- Languages
- Cover Letter

### Optional Fields
- Current Position
- Current Company
- Expected Salary
- GPA
- Professional Certifications
- Resume Upload
- Portfolio/GitHub URL

## Database

The application uses SQLite by default (for development). The database file `db.sqlite3` will be created automatically after running migrations.

For production, you should configure a more robust database like PostgreSQL or MySQL in `settings.py`.

## Media Files

Uploaded resumes are stored in the `media/resumes/` directory. Make sure this directory has proper write permissions.

## Security Notes

⚠️ **Important**: Before deploying to production:

1. Change the `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS` properly
4. Use a production-grade database
5. Set up proper file storage (e.g., AWS S3) for media files
6. Implement proper security headers
7. Use HTTPS
8. Set up proper user authentication if needed

## Customization

### Adding New Engineering Fields

Edit `applications/models.py` and add new choices to the `ENGINEERING_FIELDS` list in the `EngineeringJobApplication` model.

### Styling

Modify the CSS in `templates/base.html` to customize the appearance. The project uses Bootstrap 5, so you can also leverage Bootstrap's utility classes.

## License

This project is open source and available for use and modification.

## Support

For issues or questions, please check the Django documentation or create an issue in the project repository.




