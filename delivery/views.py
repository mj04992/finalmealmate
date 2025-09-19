from django.shortcuts import render
from django.http import HttpResponse
from .models import Customer
# Create your views here.
def index(request):
    return render(request, 'index.html')

def open_signin(request):
    return render(request, 'Signin.html')

def open_signup(request):
    return render(request, 'Signup.html')
def add_restaurant_page(request):
    return render(request,'add_restaurant.html')

def signup(request):
    #return HttpResponse("Received")
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        try:
            Customer.objects.get(username = username)
            return HttpResponse("Duplicate username not allowed")
        except:

        #Creating customer table object
            Customer.objects.create(username = username,
                                password = password,
                                email = email,
                                mobile = mobile,
                                address = address)
        
        return render(request, "signin.html")
    
def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
    try:
        Customer.objects.get(username = username,password = password)
        if username == "mohan":
            return render(request, "admin_home.html")
        else:
            return render(request, "customer_home.html")
    except Customer.DoesNotExist:
        return render(request, "fail.html")



