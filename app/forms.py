from django import forms

from app.models import*

class UserMF(forms.ModelForm):
    class Meta:
        model=User
        fields='__all__'

class ProfileMF(forms.ModelForm):
    class Meta:
        model=Profile
        fields='__all__'