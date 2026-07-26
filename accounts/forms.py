from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
class RegisterForm(UserCreationForm):
    first_name=forms.CharField(max_length=50)
    last_name=forms.CharField(max_length=50, required=False)
    email=forms.EmailField(required=True)
    class Meta:
        model=User; fields=('first_name','last_name','username','email','password1','password2')
    def clean_email(self):
        email=self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exists(): raise forms.ValidationError('An account with this email already exists.')
        return email
class ProfileForm(forms.ModelForm):
    class Meta:
        model=User; fields=('first_name','last_name','email')
        widgets={k:forms.TextInput(attrs={'class':'form-control'}) for k in ('first_name','last_name','email')}
