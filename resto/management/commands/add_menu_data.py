from django.core.management.base import BaseCommand
from resto.models import Category, Menulist


class Command(BaseCommand):
    help = 'Add sample menu categories and items to the database'

    def handle(self, *args, **options):
        # Create menu categories
        categories_data = [
            {
                'name': 'Breakfast',
                'modifier': 'Popular',
                'icon_key': 'coffee',
                'order': 1
            },
            {
                'name': 'Lunch',
                'modifier': 'Special',
                'icon_key': 'burger',
                'order': 2
            },
            {
                'name': 'Dinner',
                'modifier': 'Lovely',
                'icon_key': 'cutlery',
                'order': 3
            }
        ]

        # Create categories
        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created category: {category.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Category already exists: {category.name}')
                )

        # Sample menu items data
        menu_items_data = [
            # Breakfast items
            {
                'name': 'Chicken Burger',
                'description': 'Ipsum ipsum clita erat amet dolor justo diam',
                'price': 115.00,
                'category': categories['Breakfast'],
                'is_popular': True,
                'order': 1
            },
            {
                'name': 'Beef Burger',
                'description': 'Delicious beef patty with fresh vegetables',
                'price': 125.00,
                'category': categories['Breakfast'],
                'is_popular': True,
                'order': 2
            },
            {
                'name': 'Veggie Sandwich',
                'description': 'Fresh vegetables with special sauce',
                'price': 95.00,
                'category': categories['Breakfast'],
                'order': 3
            },
            {
                'name': 'Pancakes',
                'description': 'Fluffy pancakes with maple syrup',
                'price': 85.00,
                'category': categories['Breakfast'],
                'order': 4
            },
            {
                'name': 'Omelette',
                'description': 'Three egg omelette with cheese and herbs',
                'price': 75.00,
                'category': categories['Breakfast'],
                'order': 5
            },
            {
                'name': 'French Toast',
                'description': 'Thick bread soaked in egg and milk',
                'price': 65.00,
                'category': categories['Breakfast'],
                'order': 6
            },
            {
                'name': 'Bacon & Eggs',
                'description': 'Crispy bacon with sunny side up eggs',
                'price': 105.00,
                'category': categories['Breakfast'],
                'order': 7
            },
            {
                'name': 'Smoothie Bowl',
                'description': 'Fresh fruits with yogurt and granola',
                'price': 95.00,
                'category': categories['Breakfast'],
                'order': 8
            },

            # Lunch items
            {
                'name': 'Grilled Chicken',
                'description': 'Perfectly grilled chicken with herbs',
                'price': 145.00,
                'category': categories['Lunch'],
                'is_special': True,
                'order': 1
            },
            {
                'name': 'Fish & Chips',
                'description': 'Crispy fish with golden fries',
                'price': 135.00,
                'category': categories['Lunch'],
                'is_special': True,
                'order': 2
            },
            {
                'name': 'Caesar Salad',
                'description': 'Fresh lettuce with caesar dressing',
                'price': 85.00,
                'category': categories['Lunch'],
                'order': 3
            },
            {
                'name': 'Pasta Carbonara',
                'description': 'Creamy pasta with bacon and parmesan',
                'price': 125.00,
                'category': categories['Lunch'],
                'order': 4
            },
            {
                'name': 'Steak Sandwich',
                'description': 'Tender steak with caramelized onions',
                'price': 155.00,
                'category': categories['Lunch'],
                'order': 5
            },
            {
                'name': 'Vegetable Curry',
                'description': 'Spicy vegetable curry with rice',
                'price': 95.00,
                'category': categories['Lunch'],
                'order': 6
            },
            {
                'name': 'Club Sandwich',
                'description': 'Triple decker with turkey and bacon',
                'price': 115.00,
                'category': categories['Lunch'],
                'order': 7
            },
            {
                'name': 'Soup of the Day',
                'description': 'Chef\'s special soup with bread',
                'price': 75.00,
                'category': categories['Lunch'],
                'order': 8
            },

            # Dinner items
            {
                'name': 'Grilled Salmon',
                'description': 'Fresh salmon with lemon butter sauce',
                'price': 185.00,
                'category': categories['Dinner'],
                'is_special': True,
                'order': 1
            },
            {
                'name': 'Beef Steak',
                'description': 'Premium beef steak with garlic butter',
                'price': 225.00,
                'category': categories['Dinner'],
                'is_special': True,
                'order': 2
            },
            {
                'name': 'Lobster Pasta',
                'description': 'Fresh lobster with creamy pasta',
                'price': 195.00,
                'category': categories['Dinner'],
                'order': 3
            },
            {
                'name': 'Chicken Marsala',
                'description': 'Chicken in marsala wine sauce',
                'price': 165.00,
                'category': categories['Dinner'],
                'order': 4
            },
            {
                'name': 'Vegetable Risotto',
                'description': 'Creamy risotto with seasonal vegetables',
                'price': 135.00,
                'category': categories['Dinner'],
                'order': 5
            },
            {
                'name': 'Lamb Chops',
                'description': 'Herb-crusted lamb chops with mint sauce',
                'price': 245.00,
                'category': categories['Dinner'],
                'order': 6
            },
            {
                'name': 'Seafood Paella',
                'description': 'Spanish paella with mixed seafood',
                'price': 175.00,
                'category': categories['Dinner'],
                'order': 7
            },
            {
                'name': 'Duck Confit',
                'description': 'Slow-cooked duck with red wine sauce',
                'price': 205.00,
                'category': categories['Dinner'],
                'order': 8
            }
        ]

        # Create menu items
        for item_data in menu_items_data:
            item, created = Menulist.objects.get_or_create(
                name=item_data['name'],
                category=item_data['category'],
                defaults=item_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created menu item: {item.name} - ${item.price}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Menu item already exists: {item.name}')
                )

        self.stdout.write(
            self.style.SUCCESS('Successfully added menu data to database')
        ) 