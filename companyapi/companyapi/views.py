from django.http import HttpResponse

def home_page(request):
    print("Home page accessed") 
    return HttpResponse("Welcome to the Company API Home Page!")