from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EntryForm
from .models import Entry


def home(request):
    return render(request, 'crudapp/home.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Signup successful. You are now logged in.')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'crudapp/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
        messages.error(request, 'Username or password is incorrect.')
    else:
        form = AuthenticationForm()
    return render(request, 'crudapp/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


@login_required
def dashboard(request):
    entries = Entry.objects.order_by('-created_at')[:20]
    return render(request, 'crudapp/dashboard.html', {
        'entries': entries,
        'form': EntryForm(),
    })


@login_required
def create_entry(request):
    if request.method != 'POST':
        return redirect('dashboard')

    form = EntryForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, 'Entry saved successfully.')
        return redirect('dashboard')

    entries = Entry.objects.order_by('-created_at')[:20]
    return render(request, 'crudapp/dashboard.html', {
        'entries': entries,
        'form': form,
    })


@login_required
def edit_entry(request, pk):
    entry = get_object_or_404(Entry, pk=pk)
    if request.method == 'POST':
        form = EntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, 'Entry updated successfully.')
            return redirect('dashboard')
    else:
        form = EntryForm(instance=entry)

    return render(request, 'crudapp/entry_form.html', {
        'form': form,
        'entry': entry,
    })


@login_required
def delete_entry(request, pk):
    entry = get_object_or_404(Entry, pk=pk)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, 'Entry deleted successfully.')
        return redirect('dashboard')

    return render(request, 'crudapp/confirm_delete.html', {
        'entry': entry,
    })
