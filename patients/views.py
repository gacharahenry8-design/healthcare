from django.shortcuts import render

#

def index(request):
    return render(request,'index.html')
def gallery(request):
    return render(request,'gallery.html')
def about(request):
    return render(request,'about.html')
def appointment(request):
    return render(request,'appointment.html')
def contact(request):
    return render(request,'contact.html')
def departmentdetails(request):
    return render(request,'department-details.html')
def privacy(request):
    return render(request,'privacy.html')
