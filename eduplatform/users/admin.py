from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'full_name', 'role', 'birth_date', 'is_active')
    list_filter = ('role', 'is_active')
    search_fields = ('username', 'full_name', 'email')
    ordering = ('full_name',)

    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительно', {
            'fields': ('full_name', 'birth_date', 'role', 'photo', 'about'),
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Дополнительно', {
            'fields': ('full_name', 'birth_date', 'role', 'photo', 'about'),
        }),
    )
