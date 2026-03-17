from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView

from .models import Expense
from .forms import ExpenseForm


# -------------------------------
# Dashboard
# -------------------------------
@login_required
def dashboard(request):

    expenses = Expense.objects.filter(user=request.user)

    total = sum(expense.amount for expense in expenses)

    context = {
        'expenses': expenses,
        'total': total
    }

    return render(request, 'dashboard.html', context)


# -------------------------------
# Add Expense
# -------------------------------
@login_required
def add_expense(request):

    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()

            return redirect('dashboard')

    else:
        form = ExpenseForm()

    return render(request, 'add_expense.html', {'form': form})


# -------------------------------
# Edit Expense
# -------------------------------
@login_required
def edit_expense(request, id):

    expense = get_object_or_404(Expense, id=id, user=request.user)

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = ExpenseForm(instance=expense)

    return render(request, 'edit_expense.html', {'form': form})


# -------------------------------
# Delete Expense
# -------------------------------
@login_required
def delete_expense(request, id):

    expense = get_object_or_404(Expense, id=id, user=request.user)

    expense.delete()

    return redirect('dashboard')


# -------------------------------
# Register
# -------------------------------
def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect('dashboard')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


# -------------------------------
# Login
# -------------------------------
class CustomLoginView(LoginView):

    template_name = 'login.html'


# -------------------------------
# Logout
# -------------------------------
def logout_view(request):

    logout(request)

    return redirect('login')