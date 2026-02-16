from django import forms
from .models import *


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['caption', 'image', 'video']


class ProfileForm(forms.ModelForm):
    class Meta:
        model = profile
        fields = ['bio', 'profile_pic']


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['cmt']
