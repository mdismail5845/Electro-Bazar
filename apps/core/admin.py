from django.contrib import admin
from apps.core.models import (
    Category, SiteInfo, Currency
)

# Register your models here.

#===================== Site Info ==========================
@admin.register(SiteInfo)
class SiteInfoAdmin(admin.ModelAdmin):
    list_display = ('email','phone','address',)
    
    def has_add_permission(self, request):
        return not SiteInfo.objects.exists()
    
#===================== Category ==========================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','parent',)
    search_fields = ('name',)
    
#===================== Currency ==========================
@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    
    def has_add_permission(self, request):
        return not Currency.objects.exists()