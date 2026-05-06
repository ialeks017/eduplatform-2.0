from django.conf import settings
from django.db import models


class StudyGroup(models.Model):
    name = models.CharField('Название', max_length=255)
    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        verbose_name='Ученики',
        related_name='student_groups',
        limit_choices_to={'role': 'student'},
    )
    teachers = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        verbose_name='Преподаватели',
        related_name='teacher_groups',
        limit_choices_to={'role': 'teacher'},
    )
    subject = models.ForeignKey(
        'subjects.Subject',
        verbose_name='Предмет',
        on_delete=models.PROTECT,
        related_name='groups',
    )

    class Meta:
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'

    def __str__(self):
        return self.name


class Schedule(models.Model):
    class Period(models.TextChoices):
        EVERY_WEEK = 'every_week', 'Каждую неделю'
        EVERY_OTHER_DAY = 'every_other_day', 'Через день'
        EVERY_DAY = 'every_day', 'Каждый день'

    group = models.ForeignKey(
        StudyGroup,
        verbose_name='Группа',
        on_delete=models.CASCADE,
        related_name='schedules',
        null=True,
        blank=True,
    )
    date_start = models.DateField('Дата начала', null=True, blank=True)
    date_end = models.DateField('Дата конца', null=True, blank=True)
    period = models.CharField(
        'Период',
        max_length=20,
        choices=Period.choices,
        blank=True,
    )

    class Meta:
        verbose_name = 'Расписание'
        verbose_name_plural = 'Расписания'

    def __str__(self):
        group = self.group or '—'
        period = self.get_period_display() or '—'
        return f'Расписание {group} ({period})'
