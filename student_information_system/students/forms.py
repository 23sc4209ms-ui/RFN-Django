from django import forms
from .models import Student, Teacher


class StudentForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = Student
        fields = ['name', 'age', 'course', 'email', 'year_level']

    def clean_year_level(self):
        year_level = self.cleaned_data['year_level']

        if year_level < 1 or year_level > 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )

        return year_level


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['name', 'email', 'subject_department', 'contact_number']