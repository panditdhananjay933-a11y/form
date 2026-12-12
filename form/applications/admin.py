from django.contrib import admin
from .models import EngineeringJobApplication


@admin.register(EngineeringJobApplication)
class EngineeringJobApplicationAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'engineering_field', 'years_of_experience', 'status', 'application_date']
    list_filter = ['engineering_field', 'years_of_experience', 'status', 'application_date']
    search_fields = ['first_name', 'last_name', 'email', 'engineering_field']
    readonly_fields = ['application_date']
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone_number', 'date_of_birth', 'address', 'city', 'state', 'zip_code', 'country')
        }),
        ('Professional Information', {
            'fields': ('engineering_field', 'years_of_experience', 'current_position', 'current_company', 'expected_salary', 'available_start_date')
        }),
        ('Education', {
            'fields': ('highest_degree', 'university', 'graduation_year', 'gpa')
        }),
        ('Skills & Qualifications', {
            'fields': ('technical_skills', 'certifications', 'languages')
        }),
        ('Additional Information', {
            'fields': ('cover_letter', 'resume', 'portfolio_url')
        }),
        ('Application Status', {
            'fields': ('status', 'application_date')
        }),
    )




