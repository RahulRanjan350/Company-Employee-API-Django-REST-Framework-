from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    about = models.TextField()
    type = models.CharField(max_length=50)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
