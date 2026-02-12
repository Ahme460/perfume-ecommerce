from django import forms
from .models import Order


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'phone', 'address']
        labels = {
            'customer_name': 'Full Name',
            'phone': 'Phone Number',
            'address': 'Delivery Address',
        }
        widgets = {
            'customer_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name',
                'class': 'form-input',
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter your phone number',
                'class': 'form-input',
            }),
            'address': forms.Textarea(attrs={
                'placeholder': 'Enter your delivery address',
                'class': 'form-input',
                'rows': 3,
            }),
        }
