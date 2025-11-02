from django.core.management.base import BaseCommand
from django.core.files import File
from django.conf import settings
import os
from resto.models import AboutSection, AboutImage


class Command(BaseCommand):
    help = 'Add existing about images to the database'

    def handle(self, *args, **options):
        # Get or create the AboutSection
        about_section, created = AboutSection.objects.get_or_create(
            pk=1,
            defaults={
                'title_small': 'About Us',
                'title_main': 'Welcome to <i class="fa fa-utensils text-primary me-2"></i>Restoran',
                'intro_paragraph': 'Tempor erat elitr rebum at clita. Diam dolor diam ipsum sit.',
                'extra_paragraph': 'Aliqu diam amet diam et eos. Clita erat ipsum et lorem et sit.',
                'cta_text': 'Read More',
                'cta_url': '#',
            }
        )

        # Define the images to add
        images_data = [
            {
                'filename': 'about-1.jpg',
                'width_class': 'w-100',
                'delay': '0.1s',
                'alignment': 'start',
                'order': 1
            },
            {
                'filename': 'about-2.jpg',
                'width_class': 'w-75',
                'delay': '0.3s',
                'alignment': 'end',
                'order': 2
            },
            {
                'filename': 'about-3.jpg',
                'width_class': 'w-100',
                'delay': '0.5s',
                'alignment': 'start',
                'order': 3
            },
            {
                'filename': 'about-4.jpg',
                'width_class': 'w-75',
                'delay': '0.7s',
                'alignment': 'end',
                'order': 4
            }
        ]

        # Add images to database
        for img_data in images_data:
            image_path = os.path.join(settings.MEDIA_ROOT, 'about', img_data['filename'])
            
            if os.path.exists(image_path):
                # Check if image already exists in database
                existing_image = AboutImage.objects.filter(
                    src__endswith=img_data['filename']
                ).first()
                
                if not existing_image:
                    # Create new AboutImage object
                    with open(image_path, 'rb') as f:
                        about_image = AboutImage(
                            width_class=img_data['width_class'],
                            delay=img_data['delay'],
                            alignment=img_data['alignment'],
                            order=img_data['order']
                        )
                        about_image.src.save(img_data['filename'], File(f), save=False)
                        about_image.save()
                    
                    # Add to AboutSection
                    about_section.images.add(about_image)
                    
                    self.stdout.write(
                        self.style.SUCCESS(f'Successfully added {img_data["filename"]}')
                    )
                else:
                    self.stdout.write(
                        self.style.WARNING(f'{img_data["filename"]} already exists in database')
                    )
            else:
                self.stdout.write(
                    self.style.ERROR(f'File not found: {image_path}')
                )

        self.stdout.write(
            self.style.SUCCESS('Finished adding about images to database')
        ) 