from django.urls import path

from .import views

urlpatterns=[
    path('',views.index,name='index'),
    path('contact',views.contact,name='contact'),
    path('Register',views.Register,name='Register'),
    path('Login',views.Login,name='Login'),
    path('Logout',views.Logout,name='Logout'),
    path('heart',views.heart,name='heart'),
    path('heartpredict',views.heartpredict,name='heartpredict'),
    
]