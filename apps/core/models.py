from django.db import models
from django.core.validators import RegexValidator
from django.utils.text import slugify

# Create your models here.

#=============================== Category =============================
class Category(models.Model):
    name = models.CharField(max_length=30)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='sub_categories'
    )
    slug = models.SlugField(unique=True,blank=True, editable=False)
    def save(self, *args, **kwargs):
        base_slug = slugify(self.name)
        slug = base_slug
        n=1
        while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f'{base_slug}-{n}'
            n+=1
        self.slug = slug
        super().save(*args, **kwargs)
    
    class Meta:
        unique_together = ('name', 'parent')
    
    def __str__(self):
        if self.parent:
            return f'{self.parent.name} - {self.name}'
        return self.name

#================= Phone number Regex Validator ========================
phone_validator = RegexValidator(
    regex=r'^\+?1?\d{9,15}$',
    message='Enter a valid Phone number (ex: +8801700000000)'
)

#=========================== Site Info =================================
class SiteInfo(models.Model):
    email = models.EmailField(blank=True,null=True, max_length=50)
    phone = models.CharField(
        validators=[phone_validator],
        max_length=15,
        unique=True
    )
    address = models.CharField(max_length=50)
    
    def __str__(self):
        return self.email if self.email else 'SiteInfo'
    
#=========================== Currency ===================================
class Currency(models.Model):
    CURRENCY_CHOICES = [
        ('USD', 'US Dollar'),
        ('BDT', 'Bangladeshi Taka'),
        ('EUR', 'Euro'),
    ]
    name = models.CharField(max_length=3, choices=CURRENCY_CHOICES,default='BDT')
    
    def __str__(self):
        return self.name

    
