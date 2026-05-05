from django.db import models


class Subject(models.Model):
    name = models.CharField('Название', max_length=255)

    class Meta:
        verbose_name = 'Предмет'
        verbose_name_plural = 'Предметы'
        ordering = ['name']

    def __str__(self):
        return self.name
