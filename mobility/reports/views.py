from django.shortcuts import render, redirect
from .forms import TransportReportForm
from django.contrib.auth.decorators import login_required


@login_required
def home(request):
    return render(request, 'reports/home.html')


@login_required
def submit_report(request):

    if request.method == 'POST':
        form = TransportReportForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = TransportReportForm()

    return render(request, 'reports/submit_report.html', {'form': form})