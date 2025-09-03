from django.shortcuts import render ,HttpResponse,redirect 
from django.contrib.auth.models import User
from django.contrib.auth import authenticate ,login
from .forms import ContactForm
from django.template import loader

# Create your views here.

def homepage(request):
    return render(request,"homepage.html")


def login_view(request):
    if request.method == "POST":
        uname = request.POST.get('uname')
        pass1 = request.POST.get('password')
        user = authenticate(request, username=uname, password=pass1)
        
        if user is not None:
            login(request, user)
            return redirect("/admin/")
        else:
            return HttpResponse("Incorrect Username or Password")

    return render(request, "login.html")

def signup(request):
    # return render(request,"signup.html")
    if request.method == "POST":
        uname=request.POST.get("username")
        pass1=request.POST.get("password")
        cpass1=request.POST.get('cpass')
        if pass1 == cpass1:
            my_user = User.objects.create_user(username=uname, email=uname, password=pass1)

            my_user.save()
            return HttpResponse("user created successfully")
        
        else:
            return HttpResponse("Password do not match")
        
    return render(request,'signup.html')

# def base(request):
#     return render(request,"base2.html")

def about(request):
    return render(request,'about.html')

def Contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            template = loader.get_template('Contact.html')
            return HttpResponse("<script>alert('Message sent Successfully!');window.location.href='/Contact/';</script>") # Redirect after successful save
        else:
            form = ContactForm()  # Show empty form for GET request

        return render(request, 'Contact.html', {"form": form})


def course(request):
    return render(request,'course.html')

def detail(request):
    return render(request,'detail.html')

def feature(request):
    return render(request,'feature.html')

def team(request):
    return render(request,'team.html')

def testimonial(request):
    return render(request,"testimonial.html")



# def Contact(request):
#     if request.method == "POST":
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             form.save()
#             template = loader.get_template('Contact.html')
#             return redirect('Contact')   # Redirect after successful save
#     else:
#         form = ContactForm()  # Show empty form for GET request

#     return render(request, 'Contact.html', {"form": form})