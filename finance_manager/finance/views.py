from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import Transaction
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression, LinearRegression

# --- Mock Training Data for Core AI Logic ---
TRAINING_DATA = {
    "merchant": [
        "Starbucks", "Dunkin", "McDonalds", "Subway", "Uber", "Lyft", 
        "Shell Gas", "Chevron", "Walmart", "Target", "Costco", "Netflix", 
        "Spotify", "Comcast Cable", "Landlord Rent", "Apartment Lease", 
        "Gym Membership", "Equinox", "Pharmacy", "City Hospital", "Whole Foods", "Trader Joes"
    ],
    "category": [
        "Food & Dining", "Food & Dining", "Food & Dining", "Food & Dining", "Transportation", "Transportation",
        "Transportation", "Transportation", "Shopping", "Shopping", "Shopping", "Bills & Utilities",
        "Bills & Utilities", "Bills & Utilities", "Rent", "Rent",
        "Health & Fitness", "Health & Fitness", "Medical", "Medical", "Groceries", "Groceries"
    ]
}

def predict_category(merchant_name):
    if not merchant_name.strip():
        return "Other"
    df_train = pd.DataFrame(TRAINING_DATA)
    vectorizer = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 4))
    X = vectorizer.fit_transform(df_train['merchant'])
    y = df_train['category']
    
    model = LogisticRegression(C=10.0)
    model.fit(X, y)
    
    X_pred = vectorizer.transform([merchant_name])
    return model.predict(X_pred)[0]

def dashboard_view(request):
    if request.method == "POST":
        date = request.POST.get('date')
        merchant = request.POST.get('merchant')
        amount = request.POST.get('amount')
        tx_type = request.POST.get('type')
        
        # ML Prediction Engine Execution
        if tx_type == "Income":
            category = "Income"
        else:
            category = predict_category(merchant)
            
        Transaction.objects.create(
            date=date,
            merchant=merchant,
            amount=amount,
            type=tx_type,
            category=category
        )
        return redirect('dashboard')

    # Get data from database
    transactions = Transaction.objects.all().order_by('-date')
    
    # Financial metrics calculations
    total_income = Transaction.objects.filter(type='Income').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = Transaction.objects.filter(type='Expense').aggregate(Sum('amount'))['amount__sum'] or 0
    net_balance = total_income - total_expense

    # Chart Processing: Expenses grouped by Category
    expense_qs = Transaction.objects.filter(type='Expense').values('category').annotate(total=Sum('amount'))
    categories = [item['category'] for item in expense_qs]
    amounts = [float(item['total']) for item in expense_qs]

    # --- AI BUDGET FORECASTING ---
    forecast_dates = []
    forecast_predictions = []
    
    # Aggregate data to find trends
    daily_expenses = Transaction.objects.filter(type='Expense').values('date').annotate(total=Sum('amount')).order_by('date')
    
    if len(daily_expenses) >= 2:
        dates_ordinal = np.array([d['date'].toordinal() for d in daily_expenses]).reshape(-1, 1)
        expense_values = np.array([float(d['total']) for d in daily_expenses])
        
        forecaster = LinearRegression()
        forecaster.fit(dates_ordinal, expense_values)
        
        today = datetime.today()
        for i in range(1, 6):
            future_date = today + timedelta(days=i)
            pred = max(0.0, forecaster.predict([[future_date.toordinal()]])[0])
            forecast_dates.append(future_date.strftime('%Y-%m-%d'))
            forecast_predictions.append(round(pred, 2))
            
    zipped_forecast = zip(forecast_dates, forecast_predictions)

    context = {
        'transactions': transactions,
        'total_income': total_income,
        'total_expense': total_expense,
        'net_balance': net_balance,
        'categories': categories,
        'amounts': amounts,
        'zipped_forecast': zipped_forecast,
        'forecast_available': len(daily_expenses) >= 2
    }
    return render(request, 'finance/dashboard.html', context)