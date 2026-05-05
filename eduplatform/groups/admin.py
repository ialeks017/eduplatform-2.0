from django.contrib import admin

from .models import Schedule, StudyGroup


@admin.register(StudyGroup)
class StudyGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject')
    list_filter = ('subject',)
    filter_horizontal = ('students', 'teachers')


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'group', 'period', 'date_start', 'date_end')
    list_filter = ('period', 'group')
