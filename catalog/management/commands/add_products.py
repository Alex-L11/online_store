from django.core.management.base import BaseCommand
from catalog.models import Product, Category
from datetime import date

class Command(BaseCommand):
    help = 'Add test product to the database'

    def handle(self, *args, **kwargs):
        Product.objects.all().delete()
        Category.objects.all().delete()

        category, _ = Category.objects.get_or_create(name='смартфоны', description='новые')

        products = [
            {'name': 'Iphone 18 Pro', 'description': 'новый', 'category': category, 'price': 150000, 'created_at': date(2026, 6,18), 'updated_at': date(2026, 12, 5)},
            {'name': 'Honor X7d', 'description': 'новый', 'category': category, 'price': 25000, 'created_at': date(2026, 5, 15), 'updated_at': date(2026, 12, 1)},
            {'name': 'Samsung S26 Ultra', 'description': 'новый', 'category': category, 'price': 100000, 'created_at': date(2026, 7, 22), 'updated_at': date(2026, 12, 10)},
            {'name': 'Xiaomi 18 PRO', 'description': 'новый', 'category': category, 'price': 120000, 'created_at': date(2026, 8, 12), 'updated_at': date(2026, 12, 11)},
            {'name': 'Huawei Pura 90s PRO', 'description': 'новый', 'category': category, 'price': 85000, 'created_at': date(2026, 7, 12), 'updated_at': date(2026, 12, 11)},
        ]

        for product_data in products:
            product, created = Product.objects.get_or_create(**product_data)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully added smartphone: {product.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Smartphone already exists: {product.name}'))
