from django.shortcuts import HttpResponse, render,redirect
from .models import Cars
def home(rep):
    return render(rep, 'home.html')
def about_user(rep):
    return render(rep, 'about.html')
def features(rep):
    return render(rep, 'features.html')
def services(rep):
    return render(rep, 'services.html')
def contact(rep):
    return render(rep, 'contact.html')

def products(rep):
    data = Cars.objects.all()
    context ={
        'd': data
    }
    return render(rep, 'product.html', context)

def d_data(rep):

    if rep.method == "POST":
        b=rep.POST.get('brand')
        m=rep.POST.get('model')
        y=rep.POST.get('year')

        data = Cars.objects.create(brand=b,model=m,year=y)
        return redirect("prod")

    return render(rep, 'cars.html')


def p_update(rep,pk):
    data=Cars.objects.get(id=pk)
    if rep.method == "POST":
        b=rep.POST.get('brand')
        m=rep.POST.get('model')
        y=rep.POST.get('year')
        data = Cars(id=pk,brand=b,model=m,year=y)
        data.save()
        return redirect("prod")
    return render(rep, 'cars_updated.html',{'d':data})


def del_data(rep, pk):
    data=Cars.objects.get(id=pk)
    data.delete()
    return redirect("prod")