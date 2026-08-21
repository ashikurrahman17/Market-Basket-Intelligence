from django import forms
from .models import DatasetUpload

class DatasetForm(forms.ModelForm):
    class Meta:
        model = DatasetUpload
        fields = ['title', 'file']