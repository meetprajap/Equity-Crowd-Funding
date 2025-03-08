from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Sum, F
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect
from django.db import transaction
import json
from decimal import Decimal
from company.models import Company_details
from .models import Investment

# Create your views here.

@login_required
@require_POST
@csrf_protect
def add_funds(request):
    try:
        data = json.loads(request.body)
        amount = Decimal(str(data.get('amount', 0)))
        
        if amount < 1000:
            return JsonResponse({'success': False, 'error': 'Minimum amount is ₹1,000'})
        
        # Update user's available amount
        request.user.available_amount = F('available_amount') + amount
        request.user.save()
        request.user.refresh_from_db()
        
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})

@login_required
def investor_home(request):
    # Get user's investments
    investments = Investment.objects.filter(investor=request.user).select_related('company')
    total_invested = investments.aggregate(total=Sum('amount'))['total'] or 0
    
    # Get available companies for investment
    companies = Company_details.objects.all()
    
    context = {
        'investments': investments,
        'total_invested': total_invested,
        'companies': companies,
    }
    return render(request, 'investor/home.html', context)

@login_required
def company_detail_view(request, company_id):
    company = get_object_or_404(Company_details, id=company_id)
    investment_required = company.valuation * (company.company_equity_percentage / 100)
    
    # Calculate revenue growth
    revenue_growth_1 = calculate_growth(company.revenue_year_2, company.revenue_year_1)
    revenue_growth_2 = calculate_growth(company.revenue_year_3, company.revenue_year_2)
    
    # Calculate profit margin
    profit_margin = (company.profit_year_1 / company.revenue_year_1 * 100) if company.revenue_year_1 else 0
    
    context = {
        'company': company,
        'investment_required': investment_required,
        'revenue_growth_1': revenue_growth_1,
        'revenue_growth_2': revenue_growth_2,
        'profit_margin': profit_margin,
    }
    return render(request, 'investor/company_detail.html', context)

@login_required
@require_POST
@csrf_protect
def make_investment(request, company_id):
    try:
        data = json.loads(request.body)
        amount = Decimal(str(data.get('amount', 0)))
        company = get_object_or_404(Company_details, id=company_id)
        
        # Validate investment amount
        investment_required = company.valuation * (company.company_equity_percentage / 100)
        if amount <= 0 or amount > investment_required:
            return JsonResponse({'success': False, 'error': 'Invalid investment amount'})
            
        # Check if user has sufficient funds
        if amount > request.user.available_amount:
            return JsonResponse({'success': False, 'error': 'Insufficient funds'})
        
        # Calculate equity percentage for this investment
        equity_percentage = (amount / company.valuation) * 100
        
        # Start transaction to ensure data consistency
        with transaction.atomic():
            # Create investment
            investment = Investment.objects.create(
                investor=request.user,
                company=company,
                amount=amount,
                equity_percentage=equity_percentage
            )
            
            # Deduct amount from investor's available amount
            request.user.available_amount = F('available_amount') - amount
            request.user.save()
            
            # Add amount to entrepreneur's balance
            entrepreneur = company.entrepreneur
            entrepreneur.balance = F('balance') + amount
            entrepreneur.save()
            
            # Refresh user instances to get updated values
            request.user.refresh_from_db()
            entrepreneur.refresh_from_db()
        
        return JsonResponse({
            'success': True,
            'message': 'Investment successful!',
            'new_balance': float(request.user.available_amount)
        })
        
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})

def calculate_growth(old_value, new_value):
    if old_value and old_value != 0:
        return ((new_value - old_value) / old_value) * 100
    return 0

@login_required
def my_investments(request):
    investments = Investment.objects.filter(investor=request.user).select_related('company')
    total_invested = investments.aggregate(total=Sum('amount'))['total'] or 0
    
    context = {
        'investments': investments,
        'total_invested': total_invested,
    }
    return render(request, 'investor/my_investments.html', context)

def contact_view(request):
    return render(request, 'contact.html')

@require_POST
def contact_submit(request):
    try:
        data = json.loads(request.body)
        name = data.get('name')
        email = data.get('email')
        subject = data.get('subject')
        message = data.get('message')
        
        # Here you can add code to save the contact form data to your database
        # or send an email to your support team
        
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})