from django import forms
from accounts.models import User
from django.contrib.auth.forms import UserCreationForm


class RegistrationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('first_name','username', 'avatar', 'phone', 'email', 'password1','password2', 'gender', 'info',)
        widgets = {
           'phone': forms.NumberInput(attrs={'class': 'form-control'}),
        },
        labels = {
            'first_name': 'Имя',
            'username': 'Логин'
        }

class UserChangeForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name','username', 'avatar', 'info',)
        widgets = {
           'phone': forms.NumberInput(attrs={'class': 'form-control'}),
        },
        labels = {
            'first_name': 'Имя',
            'username': 'Логин'
        }












