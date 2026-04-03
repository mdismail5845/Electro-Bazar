from django import forms
from django.contrib import admin
from apps.accounts.models import User

class UserAdminForm(forms.ModelForm):
    division = forms.ChoiceField(required=False)
    district = forms.ChoiceField(required=False)
    upazila = forms.ChoiceField(required=False)
    union = forms.ChoiceField(required=False)

    class Meta:
        model = User
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Set initial choices for all fields
        self.fields['division'].choices = [('', 'Select Division')]
        self.fields['district'].choices = [('', 'Select District')]
        self.fields['upazila'].choices = [('', 'Select Upazila')]
        self.fields['union'].choices = [('', 'Select Union')]

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    form = UserAdminForm
    list_display = ('id','first_name','last_name','email','phone_number','zip_code','created','updated')
    search_fields = ('id','first_name','last_name','email','phone_number')
    
    class Media:
        js = ('admin/location_selects.js',)