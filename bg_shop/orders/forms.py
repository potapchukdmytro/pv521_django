from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order

        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
            'address'
        ]

        labels = {
            'first_name': "Ім'я",
            'last_name': 'Прізвище',
            'email': 'Пошта',
            'phone': 'Номер телефону',
            'address': 'Адреса доставки'
        }

        widgets = {
            'phone': forms.TextInput(attrs={
                'type': 'tel',
                'placeholder': '+380XXXXXXXXX'
            }),

            'address': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Місто, вулиця, будинок'
            })
        }