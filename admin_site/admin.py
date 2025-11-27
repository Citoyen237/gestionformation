from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Formation)
admin.site.register(Cours)
admin.site.register(Message)
admin.site.register(Apprenants)
admin.site.register(CustomUser)