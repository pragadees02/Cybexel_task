from django.urls import  path
from . import views

urlpatterns=[
    path('',views.home,name='home'),
    path('logout/',views.signout,name= 'register'),
    path('login/',views.signin,name='login'),
    path('register/',views.signup,name='register')
]