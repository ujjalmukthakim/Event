from django import forms
from .models import Login,Register

class LoginForm(forms.ModelForm):
    class Meta:
        model = Login
        fields = ('username', 'password')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Username'
            }),
            'password': forms.PasswordInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'password'
            }),
        }


from django.contrib.auth.models import User
from django import forms

class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
            'placeholder': 'Password'
        })
    )

    class Meta:
        model = User
        fields = ('username', 'password', 'email', 'first_name', 'last_name')

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Username'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Email'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'First Name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Last Name'
            }),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])  
        if commit:
            user.save()
        return user
