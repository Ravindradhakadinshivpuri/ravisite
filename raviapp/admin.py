



from django.contrib import admin
from .models import save
from .models import Info

@admin.register(save)
class saveAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'mobile', 'date')
    search_fields = ('name', 'email', 'mobile')

@admin.register(Info)
class InfoAdmin(admin.ModelAdmin):
    list_display1 = ('name', 'email', 'mobile', 'date')
    search_fields1 = ('name', 'email', 'mobile')