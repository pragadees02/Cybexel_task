from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User

class UserForm(UserCreationForm):
    first_name=forms.CharField(max_length=50)
    last_name=forms.CharField(max_length=50)

    class Meta:
        model= User
        fields = ( 'email', 'password1' , 'password2' , 'first_name' , 'last_name')

        def __str__(self,*args,**kwargs):
            super(UserForm(self)).__init__(*args,**kwargs)
