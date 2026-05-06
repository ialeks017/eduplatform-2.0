from django.contrib import admin

from .models import Lesson, LessonFile, VideoLesson


class LessonFileInline(admin.TabularInline):
    model = LessonFile
    extra = 1


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'group', 'teacher', 'scheduled_at', 'duration', 'cost')
    list_filter = ('group', 'teacher')
    search_fields = ('comment', 'homework')
    inlines = [LessonFileInline]


@admin.register(VideoLesson)
class VideoLessonAdmin(admin.ModelAdmin):
    list_display = ('__str__',)
    search_fields = ('description',)
    filter_horizontal = ('groups',)
