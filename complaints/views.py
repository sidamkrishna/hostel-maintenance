from django.shortcuts import render, redirect, get_object_or_404
from complaints.models import Complaint
from complaints.forms import ComplaintForm
from django import template
from django.contrib import messages


def home(request):
    return render(request, 'complaints/home.html')


def complaint_list(request):
    search_query = request.GET.get('search', '')
    floor_filter = request.GET.get('floor', None)

    complaints = Complaint.objects.all()

    if search_query:
        complaints = complaints.filter(student_name__icontains=search_query)
    if floor_filter:
        complaints = complaints.filter(floor=floor_filter)

    return render(
        request,
        'complaints/complaint_list.html',
        {
            'complaints': complaints,
            'search_query': search_query,
            'floor_filter': floor_filter,
        },
    )


def create_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('complaint_list')
    else:
        form = ComplaintForm()

    return render(request, 'complaints/create_complaint.html', {'form': form})


def update_complaint(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)

    if request.method == 'POST':
        form = ComplaintForm(request.POST, request.FILES, instance=complaint)
        if form.is_valid():
            form.save()
            return redirect('complaint_list')
    else:
        form = ComplaintForm(instance=complaint)

    return render(request, 'complaints/update_complaint.html', {'form': form})


def complaint_detail(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    return render(request, 'complaints/complaint_detail.html', {'complaint': complaint})


def delete_complaint(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)

    if request.method == 'POST':
        complaint.delete()
        messages.success(request, 'Complaint deleted successfully!')
        return redirect('complaint_list')

    return render(request, 'complaints/confirm_delete.html', {'complaint': complaint})


def admin_panel(request):
    return render(request, 'complaints/admin_panel.html')
