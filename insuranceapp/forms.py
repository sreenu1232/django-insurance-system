from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm

class UserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'password', 'username')

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ('mobile', 'gender',)

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ('category',)

class SubcategoryForm(forms.ModelForm):
    class Meta:
        model = Subcategory
        fields = ('category', 'subcategory',)

class PolicyForm(forms.ModelForm):
    class Meta:
        model = Policy
        fields = ('category', 'subcategory', 'policyname', 'sum', 'premium', 'tenure',)

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ('subject', 'issue', 'discription',)

class ApplyForm(forms.ModelForm):
    class Meta:
        model = Apply
        fields = ('policynumber', 'status',)
