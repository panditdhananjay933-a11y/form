from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EngineeringJobApplicationForm
from .models import EngineeringJobApplication


def job_application_form(request):
    """Handle the job application form submission."""
    if request.method == 'POST':
        form = EngineeringJobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save()
            messages.success(
                request,
                f'Thank you {application.first_name}! Your application has been submitted successfully. '
                f'We will review your application and get back to you soon.'
            )
            return redirect('application_success', application_id=application.id)
        else:
            messages.error(request, 'Please correct the errors below and try again.')
    else:
        form = EngineeringJobApplicationForm()

    return render(request, 'applications/job_application_form.html', {'form': form})


def application_success(request, application_id):
    """Display success page after application submission."""
    try:
        application = EngineeringJobApplication.objects.get(id=application_id)
    except EngineeringJobApplication.DoesNotExist:
        messages.error(request, 'Application not found.')
        return redirect('job_application_form')

    return render(request, 'applications/application_success.html', {'application': application})


def application_list(request):
    """Display list of all applications (for admin/staff use)."""
    applications = EngineeringJobApplication.objects.all()
    return render(request, 'applications/application_list.html', {'applications': applications})




