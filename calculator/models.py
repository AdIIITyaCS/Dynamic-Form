from django.db import models


class Calculation(models.Model):
    description = models.CharField(max_length=255, blank=True, null=True)
    value_a = models.FloatField(default=0)
    value_b = models.FloatField(default=0)
    formula = models.CharField(max_length=255, blank=True, null=True)
    result = models.FloatField(default=0)

    def __str__(self):
        return self.description or 'Calculation'
