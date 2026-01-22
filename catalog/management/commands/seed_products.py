from django.core.management.base import BaseCommand
from catalog.models import Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Заполнить базу данных тестовыми товарами'

    def handle(self, *args, **options):
        self.stdout.write('Создание тестовых товаров...')
        
        products = [
            {
                'name': 'Смартфон Samsung Galaxy S23',
                'description': 'Флагманский смартфон с отличной камерой и производительностью',
                'price': Decimal('79999.00'),
                'image': 'https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=500',
                'category': 'Электроника'
            },
            {
                'name': 'Ноутбук Apple MacBook Pro 14',
                'description': 'Мощный ноутбук для профессионалов с чипом M3',
                'price': Decimal('189999.00'),
                'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500',
                'category': 'Электроника'
            },
            {
                'name': 'Наушники Sony WH-1000XM5',
                'description': 'Беспроводные наушники с активным шумоподавлением',
                'price': Decimal('29999.00'),
                'image': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500',
                'category': 'Электроника'
            },
            {
                'name': 'Умные часы Apple Watch Series 9',
                'description': 'Умные часы с множеством функций для здоровья и фитнеса',
                'price': Decimal('39999.00'),
                'image': 'https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?w=500',
                'category': 'Электроника'
            },
            {
                'name': 'Планшет iPad Air',
                'description': 'Легкий и мощный планшет для работы и развлечений',
                'price': Decimal('64999.00'),
                'image': 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=500',
                'category': 'Электроника'
            },
            {
                'name': 'Кофеварка De\'Longhi',
                'description': 'Автоматическая кофемашина для приготовления эспрессо',
                'price': Decimal('45999.00'),
                'image': 'https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=500',
                'category': 'Бытовая техника'
            },
            {
                'name': 'Пылесос Dyson V15',
                'description': 'Беспроводной пылесос с мощным всасыванием',
                'price': Decimal('54999.00'),
                'image': 'https://images.unsplash.com/photo-1558317374-067fb5f30001?w=500',
                'category': 'Бытовая техника'
            },
            {
                'name': 'Холодильник Samsung',
                'description': 'Двухкамерный холодильник с технологией No Frost',
                'price': Decimal('89999.00'),
                'image': 'https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=500',
                'category': 'Бытовая техника'
            },
            {
                'name': 'Микроволновая печь LG',
                'description': 'СВЧ-печь с грилем и конвекцией',
                'price': Decimal('12999.00'),
                'image': 'https://images.unsplash.com/photo-1585659722983-3a675dabf23d?w=500',
                'category': 'Бытовая техника'
            },
            {
                'name': 'Книга "Мастер и Маргарита"',
                'description': 'Классический роман Михаила Булгакова',
                'price': Decimal('599.00'),
                'image': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=500',
                'category': 'Книги'
            },
            {
                'name': 'Книга "1984"',
                'description': 'Антиутопия Джорджа Оруэлла',
                'price': Decimal('499.00'),
                'image': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500',
                'category': 'Книги'
            },
            {
                'name': 'Книга "Гарри Поттер и философский камень"',
                'description': 'Первая книга серии о юном волшебнике',
                'price': Decimal('799.00'),
                'image': 'https://images.unsplash.com/photo-1621351183012-e2f9972dd9bf?w=500',
                'category': 'Книги'
            },
            {
                'name': 'Кроссовки Nike Air Max',
                'description': 'Удобные спортивные кроссовки для бега',
                'price': Decimal('8999.00'),
                'image': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500',
                'category': 'Одежда и обувь'
            },
            {
                'name': 'Куртка Columbia',
                'description': 'Зимняя куртка с утеплителем',
                'price': Decimal('15999.00'),
                'image': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=500',
                'category': 'Одежда и обувь'
            },
            {
                'name': 'Джинсы Levi\'s 501',
                'description': 'Классические прямые джинсы',
                'price': Decimal('6999.00'),
                'image': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=500',
                'category': 'Одежда и обувь'
            },
            {
                'name': 'Рюкзак The North Face',
                'description': 'Вместительный рюкзак для походов',
                'price': Decimal('9999.00'),
                'image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=500',
                'category': 'Аксессуары'
            },
            {
                'name': 'Солнцезащитные очки Ray-Ban',
                'description': 'Стильные очки с UV-защитой',
                'price': Decimal('12999.00'),
                'image': 'https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=500',
                'category': 'Аксессуары'
            },
            {
                'name': 'Часы Casio G-Shock',
                'description': 'Противоударные спортивные часы',
                'price': Decimal('7999.00'),
                'image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500',
                'category': 'Аксессуары'
            },
            {
                'name': 'Игровая консоль PlayStation 5',
                'description': 'Новейшая игровая консоль от Sony',
                'price': Decimal('54999.00'),
                'image': 'https://images.unsplash.com/photo-1606813907291-d86efa9b94db?w=500',
                'category': 'Игры и развлечения'
            },
            {
                'name': 'Настольная игра "Монополия"',
                'description': 'Классическая экономическая настольная игра',
                'price': Decimal('2999.00'),
                'image': 'https://images.unsplash.com/photo-1611891487603-3c5c3f4e0c3f?w=500',
                'category': 'Игры и развлечения'
            },
        ]
        
        created_count = 0
        for product_data in products:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'  ✓ Создан товар: {product.name}')
            else:
                self.stdout.write(f'  - Товар уже существует: {product.name}')
        
        self.stdout.write(
            self.style.SUCCESS(f'\nГотово! Создано {created_count} новых товаров.')
        )
        self.stdout.write(f'Всего товаров в базе: {Product.objects.count()}')
