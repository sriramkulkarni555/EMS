from django.shortcuts import render, redirect
from .forms import EnquiryForm
from .models import Enquiry
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):
    ...

def dashboard(request):

    if request.method == 'POST':
        form = EnquiryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = EnquiryForm()

    enquiries = Enquiry.objects.all().order_by('-created_at')

    return render(request, 'dashboard.html', {
        'form': form,
        'enquiries': enquiries
    })

def update_enquiry(request, id):

    enquiry = get_object_or_404(Enquiry, id=id)

    if request.method == 'POST':

        form = EnquiryForm(request.POST, instance=enquiry)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:

        form = EnquiryForm(instance=enquiry)

    return render(request, 'update.html', {'form': form})

def delete_enquiry(request, id):
    enquiry = get_object_or_404(Enquiry, id=id)
    enquiry.delete()
    return redirect('dashboard')