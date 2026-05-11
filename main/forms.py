from django import forms
from .models import Client, InsuranceContract

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'birth_date', 'phone', 'email', 'role']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }

class InsuranceContractForm(forms.ModelForm):
    class Meta:
        model = InsuranceContract
        fields = ['client', 'contract_type', 'sum_insured', 'monthly_premium', 'start_date', 'end_date', 'is_active']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }