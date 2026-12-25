from django.shortcuts import render
from django.http import HttpResponse ,JsonResponse
from .models import Profile
from django.contrib.auth.models import User
import re
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import login
from django.contrib.auth import authenticate
pattrenemail="^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
pattern_phone = r"^0[567]\d{8}$"

# Create your views here.
@csrf_exempt
def signup(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        age=request.POST.get('age')
        phone_number = request.POST.get('phone_number')
        if not username or not password or not email or not age or not phone_number:
            return JsonResponse({"error":"please enter your information"},status=400)
        try:
              age = int(age)
        except ValueError:
            return JsonResponse({"error": "age must be an integer"}, status=400)
        if age < 18:
            return JsonResponse({"error":"age must be at least 18"},status=400)
        if User.objects.filter(username=username).exists():
            return JsonResponse({"error":"username already exists"},status=400)
        if User.objects.filter(email=email).exists():
            return JsonResponse({"error":"email already exists"},status=400)
        if not re.match(pattrenemail,email):
            return JsonResponse({"error":"invalid email"},status=400)
        if not re.match(pattern_phone,phone_number):
            return JsonResponse({"error":"invalid phone number"},status=400)
        user = User.objects.create_user(
                 username=username,
                 email=email,
                 password=password
        )
        profile=Profile.objects.create(user=user , age=age,phone_number=phone_number)
        return JsonResponse({ "message":"user created successfully",
                               "username":user.username,
                               "age":user.profile.age,
                               "phone_number":user.profile.phone_number
                                        })
    else:
         return JsonResponse(
    {"error": "POST method required"},
    status=405
)
def user_login(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
