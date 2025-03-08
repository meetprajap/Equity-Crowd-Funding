from django import forms
from .models import Company_details

class CompanyRegistrationForm(forms.ModelForm):
    class Meta:
        model = Company_details
        fields = [
            'company_name', 'description', 
            'company_equity_percentage',
            'valuation',
            'profit_year_3', 'profit_year_2', 'profit_year_1',
            'revenue_year_3', 'revenue_year_2', 'revenue_year_1',
            'office_address', 'government_certificate',
            'last_year_revenue', 'last_year_profit',
            
        ]
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})