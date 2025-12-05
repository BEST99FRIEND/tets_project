from django.contrib import admin
from .models import Category, Games

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Games)
class GamesAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'price', 'category')
    search_fields = ('title',)