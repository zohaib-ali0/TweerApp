from django import forms
from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['text', 'photo']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:outline-none p-2',
                'rows': 3,
                'placeholder': 'What’s on your mind?'
            }),
            'photo': forms.ClearableFileInput(attrs={
                'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:outline-none p-2 bg-white'
            })
        }


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:outline-none p-2',
            'placeholder': 'Enter your email'
        })
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:outline-none p-2',
                'placeholder': 'Choose a username'
            }),
            'password1': forms.PasswordInput(attrs={
                'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:outline-none p-2',
                'placeholder': 'Create a password'
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:outline-none p-2',
                'placeholder': 'Confirm password'
            }),
        }
