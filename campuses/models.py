from django.db import models

# Creating a Campus table with: id, name and address
class Campus(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.name


