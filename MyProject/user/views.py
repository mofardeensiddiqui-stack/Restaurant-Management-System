from django.shortcuts import render
from django.http import HttpResponse
from .models import *

# Create your views here.
def index(request):
    x=category.objects.all()
    d={"cat":x}
    return render(request,"index.html",d)

def contact(request):
    d={}
    if request.method=="POST":
        a1=request.POST.get("name")#RAM
        a2=request.POST.get("email")#abc@gmail.com
        a3=request.POST.get("mob")#8081166200
        a4=request.POST.get("msg")#Hello
        #d={"x1":name,"x2":email,"x3":mobile,"x4":message}
        contactus(name=a1,mobile=a3,email=a2,message=a4).save()
        return HttpResponse("<script>alert('data added Successfully..'); location.href='/contact/'</script>")
        
    return render (request,"contact.html",d)

def gallery(request):
    data=igallery.objects.all()
    d={"gdata":data}
    return render(request,"gallery.html",d)

def wchoose(request):
    return render(request,"wchoose.html")

def team(request):
    return render(request,"team.html")

def mybooking(request):
    x=category.objects.all()
    d={"cat":x}
    if request.method=="POST":
        a1=request.POST.get("name")#RAM
        a2=request.POST.get("mob")#8081166200
        a3=request.POST.get("totleperson")#5
        a4=request.POST.get("date")#hello
        a5=request.POST.get("time")
        a6=request.POST.get("foodtypemain")
        a7=request.POST.get("foodtype")
        a8=request.POST.get("email")
        a9=request.POST.get("pmode")
        #d={"x1":name,"x2":email,"x3":mobile,"x4":message}
        booking(name=a1,mobno=a2,email=a8,totalperson=a3,date=a4,time=a5,foodtype=a6,mealtype=a7,paymode=a9).save()
        return HttpResponse("<script>alert('We have received your booking.we will call you back soon.'); location.href='/booking/'</script>")
    return render(request,"booking.html",d)

def foodmenu(request):
    id=request.GET.get('id')
    if id:
        x=menu.objects.filter(category=id)
    else:
        x=menu.objects.all()
    d={"mdata":x}
    return render(request,"foodmenu.html",d)

def about(request):
    return render(request,"about.html")

def services(request):
    return render(request,"services.html")