from django import forms
from .models import TransportReport

class TransportReportForm(forms.ModelForm):

    class Meta:
        model = TransportReport
        fields = ['title', 'description', 'location']