from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils import timezone
from datetime import timedelta
from dateutil.relativedelta import relativedelta

# Create your models here.
class CustomUser(AbstractUser):
    telephone = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return f"{self.username}"
    
class Formation(models.Model):
    titre= models.CharField(max_length=255, unique=True)
    image= models.ImageField(upload_to='images/')
    description = models.TextField(max_length=400,null=True,blank=True)#valeur facultative

    def __str__(self):
        return self.titre

class Cours(models.Model):
    formation=models.ForeignKey(Formation, related_name='cours', on_delete=models.CASCADE)
    titre= models.CharField(max_length=255, unique=True)
    file = models.FileField(upload_to='pdfs/')  # accepte tous les fichiers
    description = models.TextField(max_length=400,null=True,blank=True)#valeur facultative

    def __str__(self):
        return self.titre

class Apprenants(models.Model):
    formation=models.ForeignKey(Formation, related_name='apprenants', on_delete=models.CASCADE)
    user=models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    duree = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def expiration_date(self):
        """Date exacte d’expiration du code promo"""
        return self.created_at + relativedelta(months=self.duree)

    @property
    def is_expired(self):
        """Retourne True si le code est expiré"""
        return timezone.now() > self.expiration_date

class Message(models.Model):
    email = models.EmailField()
    nom = models.CharField(max_length=2555)
    objet = models.CharField(max_length=255)
    is_read = models.BooleanField(default=0)
    description = models.TextField(max_length=500,null=True,blank=True)#valeur facultative
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.nom}-{self.objet}'
    
# linda237
# manger24
# linda237@gmail.com
