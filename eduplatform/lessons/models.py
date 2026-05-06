import os

from django.conf import settings
from django.db import models


class Lesson(models.Model):
    group = models.ForeignKey(
        'groups.StudyGroup',
        verbose_name='Группа',
        on_delete=models.PROTECT,
        related_name='lessons',
    )
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name='Преподаватель',
        on_delete=models.PROTECT,
        related_name='lessons',
        limit_choices_to={'role': 'teacher'},
    )
    scheduled_at = models.DateTimeField('Дата и время')
    duration = models.PositiveIntegerField('Длительность (мин.)')
    cost = models.DecimalField('Стоимость', max_digits=10, decimal_places=2)
    comment = models.TextField('Комментарий', blank=True)
    homework = models.TextField('Домашнее задание', blank=True)

    class Meta:
        verbose_name = 'Урок'
        verbose_name_plural = 'Уроки'
        ordering = ['-scheduled_at']

    def __str__(self):
        return f'{self.group} — {self.scheduled_at:%d.%m.%Y %H:%M}'


class LessonFile(models.Model):
    lesson = models.ForeignKey(
        Lesson,
        verbose_name='Урок',
        on_delete=models.CASCADE,
        related_name='files',
    )
    file = models.FileField('Файл', upload_to='lessons/files/')

    class Meta:
        verbose_name = 'Файл урока'
        verbose_name_plural = 'Файлы урока'

    def __str__(self):
        return os.path.basename(self.file.name)


class VideoLesson(models.Model):
    video = models.FileField('Видеофайл', upload_to='lessons/videos/')
    groups = models.ManyToManyField(
        'groups.StudyGroup',
        verbose_name='Группы',
        related_name='video_lessons',
        blank=True,
    )
    description = models.TextField('Описание')

    class Meta:
        verbose_name = 'Видеоурок'
        verbose_name_plural = 'Видеоуроки'

    def __str__(self):
        text = self.description[:50]
        return f'{text}…' if len(self.description) > 50 else text
