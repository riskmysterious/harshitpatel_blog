from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    response = render(request, "index.html")
    response.set_cookie('visited', 'yes')
    return response

def about(request):
    return render(request, "about.html")

def blog(request):
    return render(request, "blog.html")

def community(request):
    if request.COOKIES.get('visitede'):
        return render(request, "community.html")
    else:
        context = {'message': 'Please login to access the community Platform'}
        return render(request, "error.html", context)  

def tool(request):
    return render(request, "tool.html") 

def login(request):
    return render(request, "login.html")

def signup(request):
    return render(request, "signup.html")