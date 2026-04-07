from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Dashboard

from django.contrib.auth.models import User


def signup_view(request):       
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, "signup.html", {"error": "Passwords do not match"})

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {"error": "Username already taken"})

        user = User.objects.create_user(username=username, password=password)

        login(request, user)

        return redirect("dashboard")

    return render(request, "signup.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})
    

    return render(request, "login.html")



@login_required(login_url="login")
def dashboard_view(request):

    if request.method == "POST":
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        Dashboard.objects.create(
            user=request.user,
            phone=phone,
            address=address
        )
        return redirect("dashboard")

    data = Dashboard.objects.filter(user=request.user)
    return render(request, "dashboard.html", {"data": data})

def update_data(request, id):
    item = get_object_or_404(Dashboard, id=id, user=request.user)

    if request.method == "POST":
        item.phone = request.POST.get("phone")
        item.address = request.POST.get("address")
        item.save()
        return redirect("dashboard")

    return render(request, "update.html", {"item": item})

def delete_data(request, id):
    item = get_object_or_404(Dashboard, id=id, user=request.user)
    item.delete()
    return redirect("dashboard")


def logout_view(request):
    logout(request)
    return redirect("login")