from django.db import models


class Course(models.Model):
    title = models.CharField("Название", max_length=200)
    short_description = models.CharField("Краткое описание", max_length=250)
    description = models.TextField("Полное описание")
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    duration_weeks = models.PositiveIntegerField("Длительность, недель")
    image = models.ImageField("Изображение", upload_to="courses/", blank=True)
    is_active = models.BooleanField("Активен", default=True)
    created_at = models.DateTimeField("Создан", auto_now_add=True)

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"
        ordering = ["title"]

    def __str__(self):
        return self.title
