from django.urls import reverse_lazy
from django.views.generic import FormView
from apps.accounts.models import User
from django.contrib import messages
from apps.accounts.forms import UserRegistrationForm, UserLoginForm

# Create your views here.

class RegisterView(FormView):
    template_name = 'register.html'
    form_class = UserRegistrationForm
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        form.save()
        messages.success(self.request,'Registration Successfull! You can login now')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Invalid Input!')
        return super().form_invalid(form)
    
class LoginView(FormView):
    template_name = 'login.html'
    form_class = UserLoginForm
    success_url = reverse_lazy('register')
    
    def form_valid(self, form):
        user = form.cleaned_data['user']
        login(self.request, user)
        messages.success(self.request, f'Welcome {user.first_name}!')
        return super().form_valid(form)
    def form_invalid(self, form):
        messages.error(self.request, 'Invalid Credientials!')
        return super().form_invalid(form)
    