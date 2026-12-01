from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Profile, Project, Skill, Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['name', 'title', 'bio', 'image', 'github', 'linkedin', 'facebook', 'twitter', 'email']


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'image', 'github_link', 'live_link']


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'level']


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))