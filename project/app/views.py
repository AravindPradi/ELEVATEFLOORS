from django.shortcuts import render, get_object_or_404, redirect
from . models import Services, Blog, Gallery, Client, Faq, Enquiry
from django.contrib.auth.decorators import login_required
from django.contrib import auth
from django.contrib import messages



def home(request):
    services = Services.objects.all() 
    gallery = Gallery.objects.all()
    blog =  Blog.objects.all()
    
    context = {
        'services':services,
        'gallery':gallery,
        'blog':blog
    }
    return render(request,'home.html',context=context)


def services(request,pk):
    services = get_object_or_404(Services,id=pk)
    service = Services.objects.all()
    context = {
        'services':services,
        'service':service
    }
    return render(request,'services.html',context=context)


def gallery(request):
    gallery = Gallery.objects.all()
    services = Services.objects.all()
    context = {
        'gallery':gallery,
        'services':services
    }
    return render(request,'gallery.html',context=context)

def about(request):
    
    service = Services.objects.all()
    context = {
        'service':service
    }
    return render(request,'about.html',context=context)

def projects(request):
    service = Services.objects.all()
    client = Client.objects.all()

    context = {
        'services' : services,
        'service' : service,
        'client' : client
    }
    return render(request,'projects.html',context=context)


def blog(request,pk):
    blog = get_object_or_404(Blog,id=pk)
    service = Services.objects.all()

    context = {
        'blog':blog,
        'service':service

    }
    return render(request,'blogs.html',context=context)

def all_blogs(request):
    blog = Blog.objects.all()
    service = Services.objects.all()
    context = {
        'blog':blog,
        'service':service
    }
    return render(request,'blogs_all.html',context=context)


def faq(request):
    service = Services.objects.all()
    faq = Faq.objects.all()
    context = {
        'service':service,
        'faq':faq
    }
    return render(request,'faq.html',context=context)


def contact(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        mail = request.POST.get('email')
        message = request.POST.get('message')

        data = Enquiry.objects.create(name=name, mail=mail, message=message)
        data.save()
        messages.success(request,"Your enquiry send successfully")
        return redirect('contact')


    service = Services.objects.all()
    context = {
        'service':service
    }
    

    return render(request,'contact.html',context=context)


def data(request):
    data = Enquiry.objects.all()
    context = {
        'data':data
    }
    return render(request,'data.html',context=context)



