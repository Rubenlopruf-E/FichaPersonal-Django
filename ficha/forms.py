from django import forms
from .models import Ficha

class FichaForm(forms.ModelForm):
    class Meta:
        model = Ficha
        fields = '__all__'
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type':'date', 'class':'form-control'}),
        }
