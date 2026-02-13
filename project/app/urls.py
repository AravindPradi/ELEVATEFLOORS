from django.urls import path
from . import views

urlpatterns = [

    path('',views.home,name='home'),

    path('services/<int:pk>/',views.services,name='services'),

    path('gallery',views.gallery,name='gallery'),

    path('about',views.about,name='about'),

    path('projects',views.projects,name='projects'),

    path('blog/<int:pk>/',views.blog,name='blog'),

    path('all_blogs',views.all_blogs,name='all_blogs'),

    path('faq',views.faq,name='faq'),

    path('contact',views.contact,name='contact'),

# see-data--admin

    path('admindata',views.data,name='data'),

    

]