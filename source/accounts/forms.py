from django import forms
from accounts.models import User


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name','username', 'avatar', 'phone', 'email', 'password', 'gender', 'info',)

        widgets = {
           'phone': forms.NumberInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        },
        labels = {
            'password': 'Пароль',
            'first_name': 'Имя',
        }



