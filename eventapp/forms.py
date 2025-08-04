from django import forms
from .models import Event, Category, Participant


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'description', 'start_date', 'time', 'location', 'category', 'participant']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Event Name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200 resize-none',
                'rows': 3,
                'placeholder': 'Event Description'
            }),
            'start_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200'
            }),
            'time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200'
            }),
            'location': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Event Location'
            }),
            'category': forms.Select(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200'
            }),
            'participant': forms.CheckboxSelectMultiple()  # ✅ This renders checkboxes
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Category Name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200 resize-none',
                'rows': 3,
                'placeholder': 'Category Description'
            }),
        }


class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ('name', 'email')
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Participant Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'block w-full px-4 py-2 text-gray-800 border border-gray-300 rounded-md shadow-sm focus:ring focus:ring-blue-200',
                'placeholder': 'Participant Email'
            }),
        }
