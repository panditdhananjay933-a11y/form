from django.db import models
from django.core.validators import RegexValidator


class EngineeringJobApplication(models.Model):
    # Engineering Specializations
    ENGINEERING_FIELDS = [
        ('civil', 'Civil Engineering'),
        ('mechanical', 'Mechanical Engineering'),
        ('electrical', 'Electrical Engineering'),
        ('computer', 'Computer Engineering'),
        ('software', 'Software Engineering'),
        ('chemical', 'Chemical Engineering'),
        ('aerospace', 'Aerospace Engineering'),
        ('biomedical', 'Biomedical Engineering'),
        ('environmental', 'Environmental Engineering'),
        ('industrial', 'Industrial Engineering'),
        ('other', 'Other'),
    ]

    EXPERIENCE_LEVELS = [
        ('fresh', 'Fresh Graduate'),
        ('1-2', '1-2 years'),
        ('3-5', '3-5 years'),
        ('6-10', '6-10 years'),
        ('10+', '10+ years'),
    ]

    # Personal Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
    )
    phone_number = models.CharField(validators=[phone_regex], max_length=17)
    date_of_birth = models.DateField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100, default='United States')

    # Professional Information
    engineering_field = models.CharField(max_length=50, choices=ENGINEERING_FIELDS)
    years_of_experience = models.CharField(max_length=10, choices=EXPERIENCE_LEVELS)
    current_position = models.CharField(max_length=200, blank=True)
    current_company = models.CharField(max_length=200, blank=True)
    expected_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    available_start_date = models.DateField()

    # Education
    highest_degree = models.CharField(max_length=100)
    university = models.CharField(max_length=200)
    graduation_year = models.IntegerField()
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)

    # Skills and Qualifications
    technical_skills = models.TextField(help_text="List your technical skills (e.g., AutoCAD, MATLAB, Python, etc.)")
    certifications = models.TextField(blank=True, help_text="List any professional certifications")
    languages = models.TextField(help_text="Languages you speak (e.g., English, Spanish, etc.)")

    # Additional Information
    cover_letter = models.TextField(help_text="Why are you interested in this position?")
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    portfolio_url = models.URLField(blank=True, help_text="Link to your portfolio or GitHub profile")

    # Application Metadata
    application_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('reviewing', 'Under Review'),
            ('shortlisted', 'Shortlisted'),
            ('rejected', 'Rejected'),
            ('accepted', 'Accepted'),
        ],
        default='pending'
    )

    class Meta:
        ordering = ['-application_date']
        verbose_name = 'Engineering Job Application'
        verbose_name_plural = 'Engineering Job Applications'

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.engineering_field}"




