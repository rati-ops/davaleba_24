from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["first_name", "last_name", "email", "age", "course"]
        widgets = {
            "first_name": forms.TextInput(
                attrs={
                    "placeholder": "შეიყვანეთ სახელი",
                    "required": True,
                }
            ),
            "last_name": forms.TextInput(
                attrs={
                    "placeholder": "შეიყვანეთ გვარი",
                    "required": True,
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "placeholder": "example@domain.com",
                    "required": True,
                }
            ),
            "age": forms.NumberInput(
                attrs={
                    "placeholder": "16 - 60",
                    "min": 16,
                    "max": 60,
                    "required": True,
                }
            ),
            "course": forms.TextInput(
                attrs={
                    "placeholder": "შეიყვანეთ კურსის დასახელება",
                    "required": True,
                }
            ),
        }