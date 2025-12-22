from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from adminapp.models import*
from django.http import HttpResponse
# Create your views here.
# def Register_user(request):
#     if request.method=='POST':
#         username=request.POST['username']
#         email=request.POST['email']
#         password=request.POST['password']
#         confirm_password=request.POST['confirm_password']
#         if password!=confirm_password:
#             return render(request,'register.html',{'error':'Passwords do not match!'})
#         if User.objects.filter(username=username).exists():
#             return render(request,'register.html',{'error':'Username already taken!'})
#         user=User.objects.create_user(username=username,email=email,password=password)
#         user.save()
#         return redirect(login_user)
#     return render(request,'register.html')   
# def login_user(request):
#     if request.method=="POST":
#         username=request.POST.get('username')
#         password=request.POST.get('password')
#         user=authenticate(request,username=username,password=password)
#         if user is not None:
#             login(request,user)
#             if user.is_superuser:
#                 return redirect('/admin')
#             else:
#                 return redirect('dashboard1')
#         else:
#             messages.error(request,"Invalid username or password!")
#             return render(request,'login.html')
#     return render(request,'login.html')
# @login_required(login_url='login_user')
# def dashboard1(request):
#     return render(request,'dashboard.html')
# def logout_user(request):
#     logout(request) 
#     return redirect('login_user')
def userindex(request):
    books=Book.objects.all()
    cat=Category.objects.all()
    return render(request,'user_app/userindex.html',{'books':books,'cat':cat})
def category(request,id):
    category=Category.objects.get(id=id)
    books=Book.objects.filter(category=category)
    return render(request,'user_app/userindex.html',{'category': category,
        'books': books,
        'cat': Category.objects.all()   
    })
def session_login(request):
   if request.method == "POST":
       username = request.POST.get('username') 
       password = request.POST.get('password') 

       try:
          user=User.objects.get(username=username)

          if user.check_password(password):
            request.session['user_id'] = user.id 
            request.session['username'] = user.username 
            request.session['email'] = user.email 
            response=redirect('session_dashboard') 
            response.set_cookie('username', user.username, max_age=3600)
            response.set_cookie('email', user.email, max_age=3600)
            return response 
          else: 
                return HttpResponse("Invalid Password")
       except User.DoesNotExist: 
            return HttpResponse("User does not exist")
   return render(request, 'user_app/login.html')

def session_dashboard(request):
    username_session = request.session.get('username') 
    username_cookie=request.COOKIES.get('username')
    if 'username' in request.session:
        return render(request, 'user_app/dashboard.html',{'username': username_session,'cookie_user':username_cookie}) 
    else: 
        return redirect('session_login')
def session_logout(request):
    request.session.flush()
    return redirect('session_login')