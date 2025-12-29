
from django.contrib import admin
from django.urls import path,include
from pages.views import home_page,servicepage,loginform,registerForm,dashboard,second,actu,contact
from dataP.views import datadef,graplo



urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home_page , name='HOME PAGE'), 
    path('service/',servicepage, name='NOTRE SERVICE'),
    path('login/',loginform, name='LOGIN'),
    path('login/inscription/', registerForm , name ="SECONDPAGE"),   
    path('inscription/', registerForm , name ="INSCRIPTION"),
    path('dash/',dashboard , name='DASHBOARD'),
    path('data/',datadef),
    path('importer/',graplo,name='my_view'),
    path('home_page/home/my_view/',graplo,name='dash'),
    path('home_page/home/',second,name='page2'),
    path('login/page2/', second , name ="pagetani"), 
    path('login/my_view',graplo, name='dashdash'),
    path('login/service/',servicepage, name='sevice2'),
    path('actualite/',actu, name='Actualites'),
    path('contact/',contact, name='Actualites'),

]
   

