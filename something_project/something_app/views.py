from django.shortcuts import redirect, render
from .forms import StudentForm


def student_register(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("registration_success")
    else:
        form = StudentForm()

    return render(request, "something_app/student_form.html", {"form": form})


def registration_success(request):
    return render(request, "something_app/success.html")

