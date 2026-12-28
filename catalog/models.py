from django.db import models

class Product(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name='Продукт',
        help_text='Введите название продукта'
    )
    description = models.TextField(
        verbose_name='Описание продукта',
        help_text='Введите описание продукта',
        blank=True,
        null=True,
    )
    photo = models.ImageField(
        upload_to='catalog/photo',
        blank=True,
        null=True,
        verbose_name='Фото',
        help_text='Загрузите фото продукта',
    )
    category = models.ForeignKey('Category',
        on_delete=models.SET_NULL,
        verbose_name='Категория',
        help_text='Введите категорию продукта',
        null=True,
        blank=True,
        related_name='products',
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена за покупку',
        help_text='Введите цену за покупку',
    )
    created_at = models.DateField(
        verbose_name='Дата создания',
        help_text='Введите дату создания',
    )
    updated_at = models.DateField(
        verbose_name='Дата последнего изменения',
        help_text='Введите дату последнего изменения',
    )

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name='Категория',
        help_text='Введите категорию продукта',
    )
    description = models.TextField(
        verbose_name='Описание категории',
        help_text='Введите описание категории',
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return f'{self.name} ({self.description})'
