from django.urls import path
from . import views

urlpatterns=[
    path("",views.main, name ="index"),
    path("login",views.login, name ="login"),
    path("signuppage",views.signuppage,name = "signuppage"),
    path("signup/", views.signup, name="signup"),
     path("customerlist/", views.customerlist, name="customerlist"),

]