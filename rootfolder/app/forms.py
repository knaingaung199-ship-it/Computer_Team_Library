from django import forms
from .models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full border border-zinc-300 rounded-md p-2 text-sm outline-none placeholder text-gray-500', 'placeholder': 'Enter your name'}),
            'email': forms.EmailInput(attrs={'class': 'w-full border border-zinc-300 rounded-md p-2 text-sm outline-none placeholder text-gray-500', 'placeholder': 'Your email'}),
            'gender': forms.Select(attrs={'class': 'hidden', 'id': 'id_gender'}),            
            'address': forms.TextInput(attrs={'class': 'w-full border border-zinc-300 rounded-md p-2 text-sm outline-none placeholder text-gray-500', 'placeholder': 'Where you live'}),
            'subject': forms.TextInput(attrs={'class': 'w-full border border-zinc-300 rounded-md p-2 text-sm outline-none placeholder text-gray-500', 'placeholder': 'Subject your learn'}),
            'message': forms.Textarea(attrs={'rows': 3, 'class': 'w-full border border-zinc-300 rounded-md p-2 text-sm outline-none placeholder text-gray-500', 'placeholder': 'Write your message....'}),
        }