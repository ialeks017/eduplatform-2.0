from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        SUPERUSER = 'superuser', 'Суперпользователь'
        ADMIN = 'admin', 'Администратор'
        TEACHER = 'teacher', 'Преподаватель'
        STUDENT = 'student', 'Ученик'

    full_name = models.CharField('ФИО', max_length=255)
    birth_date = models.DateField('Дата рождения')
    role = models.CharField(
        'Статус',
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )
    photo = models.ImageField('Фото', upload_to='users/photos/', blank=True, null=True)
    about = models.TextField('О себе', blank=True)

    REQUIRED_FIELDS = ['full_name', 'birth_date', 'email']

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.full_name or self.username
