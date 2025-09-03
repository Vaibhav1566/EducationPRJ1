from django.shortcuts import render
from django.http import HttpResponse 

def home(request):
    # return HttpResponse("<h1>Hello Django</h1> <p>This is our new project.</p>")
    return HttpResponse("<table style='border:2px,solid,black ; padding:10px'><thead><tr border='1'><th>Name</th><th>Age</th></tr></thead><tr><td>Vaibhav</td><td>21</td></tr><tr><td>Piyush</td><td>18</td></tr></table>")
    # return HttpResponse("<h1>Hello Django</h1> <p><b>This is our new project.</b></p>")


def home(request):
    return HttpResponse(request,"students/home.html")


# Create your views here.
