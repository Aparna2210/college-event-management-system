from django.db import models


class Event(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    venue = models.CharField(max_length=100)
    image = models.ImageField(upload_to='event_images/', null=True, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Registration(models.Model):

    POSITION_CHOICES = [
        ('1st', '1st Position'),
        ('2nd', '2nd Position'),
        ('3rd', '3rd Position'),
    ]

    event = models.ForeignKey(Event, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    department = models.CharField(max_length=100)
    semester = models.CharField(max_length=20)

    team_name = models.CharField(max_length=100, blank=True)

    is_winner = models.BooleanField(default=False)

    position = models.CharField(
        max_length=10,
        choices=POSITION_CHOICES,
        blank=True,
        null=True
    )

    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name