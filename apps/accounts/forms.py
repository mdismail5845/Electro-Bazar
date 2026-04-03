from django import forms
from django.contrib.auth import authenticate 
from django.contrib.auth.forms import UserCreationForm
from apps.accounts.models import User
from django_countries.fields import CountryField

class UserRegistrationForm(UserCreationForm):
    country = forms.ChoiceField(
        choices=CountryField().choices,
        initial='BD'
    )
    class Meta:
        model = User
        fields = [
            'first_name','last_name','email', 'phone_number', 'country', 'division',
            'district', 'upazila', 'union', 'area', 'zip_code',
            'password1', 'password2'
            ]
        widgets = {
            'zip_code' : forms.TextInput(attrs={'maxlength':4})
        }
        def clean_email(self):
            email = self.cleaned_data['email']
            if User.objects.filter(email=email).exists():
                raise forms.ValidationError('Email already exists!')
            return email
        
        def clean_phone_number(self):
            phone = self.cleaned_data['phone_number']
            if User.objects.filter(phone_number=phone).exists():
                raise ValueError('Phone Number already exists!')
            return phone
        
        
class UserLoginForm(forms.Form):
    email = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput, max_length=20)
    
    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')
        if email and password:
            from apps.accounts.models import User
            try:
                email = User.objects.get(email=email)
            except User.DoesNotExist:
                email = email
                
            user = authenticate(email=email, password=password)
            if not user:
                raise forms.ValidationError('Invalid Credientials')
            cleaned_data['user'] = user
        return cleaned_data