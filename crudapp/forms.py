from django import forms

from .models import Entry


class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['name', 'email', 'contact_number', 'address', 'message']
        widgets = {
            'name': forms.TextInput(
                attrs={
                    'placeholder': 'Full name',
                    'autocomplete': 'name',
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'Email address',
                    'autocomplete': 'email',
                }
            ),
            'contact_number': forms.TextInput(
                attrs={
                    'placeholder': '+91 98765 43210',
                    'autocomplete': 'tel',
                }
            ),
            'address': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'Street address, city, zip',
                }
            ),
            'message': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Your message or notes',
                }
            ),
        }
