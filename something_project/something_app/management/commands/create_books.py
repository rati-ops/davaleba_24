
import random

from faker import Faker
from django.core.management.base import BaseCommand
from something_app.models import Author, Book


class Command(BaseCommand):
    help = "Create 50 random books"

    def handle(self, *args, **kwargs):
        fake = Faker()

        authors = list(Author.objects.all())

        if not authors:
            self.stdout.write(self.style.ERROR("No authors found!"))
            return

        books = []

        for _ in range(50):
            books.append(Book(title=fake.sentence(nb_words=4),publication_year=random.randint(1950, 2026),author=random.choice(authors)))

        Book.objects.bulk_create(books)

        self.stdout.write(self.style.SUCCESS("50 books created successfully!"))

