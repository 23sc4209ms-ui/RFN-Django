from django.db import models
from django.db import transaction
from django.utils import timezone


class IdentifierCounter(models.Model):
    entity = models.CharField(max_length=20)
    year = models.PositiveSmallIntegerField()
    value = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['entity', 'year'],
                name='unique_identifier_counter_per_year',
            ),
        ]


def _next_identifier(model, entity, code, field_name):
    year = timezone.localdate().year % 100
    counter, _ = IdentifierCounter.objects.select_for_update().get_or_create(
        entity=entity,
        year=year,
    )

    while True:
        counter.value += 1
        identifier = f'{year:02d}-{code}-{counter.value:04d}'
        if not model.objects.filter(**{field_name: identifier}).exists():
            break

    counter.save(update_fields=['value'])
    return identifier


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField(default='example@gmail.com', unique=True)
    year_level = models.IntegerField(default=1)
    student_id = models.CharField(max_length=20, unique=True, blank=True)

    def __str__(self):
        return f"{self.student_id}"

    def save(self, *args, **kwargs):
        if not self.student_id:
            with transaction.atomic():
                self.student_id = _next_identifier(
                    Student,
                    'student',
                    'SC',
                    'student_id',
                )
                return super().save(*args, **kwargs)
        return super().save(*args, **kwargs)


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, unique=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    subject_department = models.CharField(
        max_length=100,
        verbose_name='Subject / Department',
    )
    contact_number = models.CharField(max_length=30)

    def __str__(self):
        return f'{self.teacher_id} - {self.name}'

    def save(self, *args, **kwargs):
        if not self.teacher_id:
            with transaction.atomic():
                self.teacher_id = _next_identifier(
                    Teacher,
                    'teacher',
                    'TC',
                    'teacher_id',
                )
                return super().save(*args, **kwargs)
        return super().save(*args, **kwargs)