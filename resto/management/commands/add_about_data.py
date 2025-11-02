from django.core.management.base import BaseCommand
from resto.models import AboutSection, AboutStat, TeamMember


class Command(BaseCommand):
    help = 'Add sample about page data'

    def handle(self, *args, **options):
        # Create About Sections
        sections_data = [
            {
                'title': 'Our Story',
                'subtitle': 'A Journey of Culinary Excellence',
                'description': 'Founded in 2010, Cricket Restaurant began as a small family-owned establishment with a big dream: to serve the most authentic and delicious cuisine in town. Over the years, we have grown from a humble eatery to a beloved destination for food enthusiasts from all walks of life.',
                'order': 1
            },
            {
                'title': 'Our Philosophy',
                'subtitle': 'Quality, Tradition, and Innovation',
                'description': 'We believe that great food starts with great ingredients. That\'s why we source only the finest, freshest ingredients from local farmers and suppliers. Our chefs combine traditional cooking methods with modern techniques to create dishes that are both familiar and exciting.',
                'order': 2
            },
            {
                'title': 'Our Commitment',
                'subtitle': 'Excellence in Every Detail',
                'description': 'From the moment you step through our doors, we want you to feel like family. Our dedicated staff works tirelessly to ensure that every aspect of your dining experience exceeds your expectations. We take pride in our attention to detail and our commitment to customer satisfaction.',
                'order': 3
            }
        ]

        for section_data in sections_data:
            AboutSection.objects.get_or_create(
                title=section_data['title'],
                defaults=section_data
            )
            self.stdout.write(
                self.style.SUCCESS(f'Successfully created about section: {section_data["title"]}')
            )

        # Create Stats
        stats_data = [
            {
                'title': 'Happy Customers',
                'value': '10,000+',
                'icon': 'fa fa-smile',
                'order': 1
            },
            {
                'title': 'Years of Experience',
                'value': '13+',
                'icon': 'fa fa-calendar',
                'order': 2
            },
            {
                'title': 'Awards Won',
                'value': '25+',
                'icon': 'fa fa-trophy',
                'order': 3
            },
            {
                'title': 'Team Members',
                'value': '50+',
                'icon': 'fa fa-users',
                'order': 4
            }
        ]

        for stat_data in stats_data:
            AboutStat.objects.get_or_create(
                title=stat_data['title'],
                defaults=stat_data
            )
            self.stdout.write(
                self.style.SUCCESS(f'Successfully created stat: {stat_data["title"]}')
            )

        # Create Team Members
        team_data = [
            {
                'name': 'Chef Michael Johnson',
                'position': 'Head Chef',
                'bio': 'With over 15 years of culinary experience, Chef Michael brings creativity and passion to every dish. His expertise in fusion cuisine has earned him recognition across the industry.',
                'order': 1
            },
            {
                'name': 'Sarah Williams',
                'position': 'Restaurant Manager',
                'bio': 'Sarah ensures that every guest receives exceptional service. Her attention to detail and warm personality make her the perfect host for our restaurant.',
                'order': 2
            },
            {
                'name': 'David Chen',
                'position': 'Sous Chef',
                'bio': 'David specializes in Asian cuisine and brings authentic flavors to our menu. His innovative approach to traditional dishes delights our customers.',
                'order': 3
            },
            {
                'name': 'Emily Rodriguez',
                'position': 'Pastry Chef',
                'bio': 'Emily creates the most delectable desserts that are both beautiful and delicious. Her artistic flair and technical skill make our desserts unforgettable.',
                'order': 4
            }
        ]

        for member_data in team_data:
            TeamMember.objects.get_or_create(
                name=member_data['name'],
                defaults=member_data
            )
            self.stdout.write(
                self.style.SUCCESS(f'Successfully created team member: {member_data["name"]}')
            )

        self.stdout.write(
            self.style.SUCCESS('Successfully added all about page data!')
        ) 