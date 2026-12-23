from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField(
        validators=[
            MinValueValidator(16, message="ასაკი უნდა იყოს მინიმუმ 16 წელი."),
            MaxValueValidator(60, message="ასაკი უნდა იყოს მაქსიმუმ 60 წელი."),
        ]
    )
    course = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.course})"

