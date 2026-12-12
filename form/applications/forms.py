from django import forms
from .models import EngineeringJobApplication


class EngineeringJobApplicationForm(forms.ModelForm):
    class Meta:
        model = EngineeringJobApplication
        fields = [
            'first_name', 'last_name', 'email', 'phone_number', 'date_of_birth',
            'address', 'city', 'state', 'zip_code', 'country',
            'engineering_field', 'years_of_experience', 'current_position',
            'current_company', 'expected_salary', 'available_start_date',
            'highest_degree', 'university', 'graduation_year', 'gpa',
            'technical_skills', 'certifications', 'languages',
            'cover_letter', 'resume', 'portfolio_url'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your first name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your last name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1234567890'
            }),
            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Street address'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'City'
            }),
            'state': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'State/Province'
            }),
            'zip_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ZIP/Postal code'
            }),
            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Country'
            }),
            'engineering_field': forms.Select(attrs={
                'class': 'form-control'
            }),
            'years_of_experience': forms.Select(attrs={
                'class': 'form-control'
            }),
            'current_position': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your current job title (if applicable)'
            }),
            'current_company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your current company (if applicable)'
            }),
            'expected_salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Expected annual salary (optional)',
                'step': '0.01'
            }),
            'available_start_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'highest_degree': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Bachelor of Science in Engineering'
            }),
            'university': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Name of your university'
            }),
            'graduation_year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Year of graduation',
                'min': '1950',
                'max': '2030'
            }),
            'gpa': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'GPA (optional)',
                'step': '0.01',
                'min': '0',
                'max': '4.0'
            }),
            'technical_skills': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'List your technical skills separated by commas (e.g., AutoCAD, MATLAB, Python, SolidWorks)'
            }),
            'certifications': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'List any professional certifications (optional)'
            }),
            'languages': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Languages you speak (e.g., English, Spanish, French)'
            }),
            'cover_letter': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Tell us why you are interested in this position and why you would be a great fit...'
            }),
            'resume': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.doc,.docx'
            }),
            'portfolio_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://your-portfolio.com or https://github.com/yourusername'
            }),
        }
        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email Address',
            'phone_number': 'Phone Number',
            'date_of_birth': 'Date of Birth',
            'address': 'Street Address',
            'city': 'City',
            'state': 'State/Province',
            'zip_code': 'ZIP/Postal Code',
            'country': 'Country',
            'engineering_field': 'Engineering Field',
            'years_of_experience': 'Years of Experience',
            'current_position': 'Current Position',
            'current_company': 'Current Company',
            'expected_salary': 'Expected Salary (Annual)',
            'available_start_date': 'Available Start Date',
            'highest_degree': 'Highest Degree',
            'university': 'University/College',
            'graduation_year': 'Graduation Year',
            'gpa': 'GPA',
            'technical_skills': 'Technical Skills',
            'certifications': 'Professional Certifications',
            'languages': 'Languages',
            'cover_letter': 'Cover Letter',
            'resume': 'Upload Resume',
            'portfolio_url': 'Portfolio/GitHub URL',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make certain fields required
        self.fields['first_name'].required = True
        self.fields['last_name'].required = True
        self.fields['email'].required = True
        self.fields['phone_number'].required = True
        self.fields['date_of_birth'].required = True
        self.fields['address'].required = True
        self.fields['city'].required = True
        self.fields['state'].required = True
        self.fields['zip_code'].required = True
        self.fields['engineering_field'].required = True
        self.fields['years_of_experience'].required = True
        self.fields['available_start_date'].required = True
        self.fields['highest_degree'].required = True
        self.fields['university'].required = True
        self.fields['graduation_year'].required = True
        self.fields['technical_skills'].required = True
        self.fields['languages'].required = True
        self.fields['cover_letter'].required = True




