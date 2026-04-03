from django.contrib.auth.models import (
    BaseUserManager, AbstractUser, PermissionsMixin
)
from django.db import models
from django_countries.fields import CountryField
from django.core.validators import RegexValidator



# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self,email, password=None, **extra_fields):
        if not email:
            raise ValueError('Please enter a valid email!')
        user = self.model(email=email,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self,email, username, password=None,**extra_fields):
        if not username:
            raise ValueError('Please enter a valid username')
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_active', True)
        
        user = self.model(username=username,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    

#==================Phone Number Validator================
phone_validator = RegexValidator(
    regex=r'^\+?1?\d{9,15}$',
    message='Enter a valid Phone number (ex: +8801700000000)'
)

class User(AbstractUser,PermissionsMixin):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(validators=[phone_validator],max_length=15,unique=True)
    #================== Address Options ====================
    country = CountryField()
    division = models.CharField(max_length=50)
    district = models.CharField(max_length=50)
    upazila = models.CharField(max_length=50)
    union = models.CharField(max_length=50)
    area = models.CharField(max_length=150)
    zip_code = models.CharField(
        max_length=4,
        validators=[RegexValidator(r'^\d{4}$', message="ZIP code must be 4 digits")],
    )
    #=================== Flags =============================
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=True)
    is_seller = models.BooleanField(default=False)
    
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    objects = UserManager()
    
    
    
    def __str__(self):
        return self.email
    
    
    
    