from django.db import models

NATIONALITY_CHOICES = (
    ('BRAZIL', 'Brasil'),
    ('USA', 'Estados Unidos'),
    ('WALES', 'País de Gales'),
    ('AUSTRALIA', 'Austrália'),
    ('ISRAEL', 'Israel'),
)


class Actor(models.Model):
    name = models.CharField(max_length=150)
    birthday = models.DateField(null=True, blank=True)
    nationality = models.CharField(
        max_length=100,
        choices=NATIONALITY_CHOICES,
        null=True,
        blank=True
        )
    
    class Meta:
        ordering = ['name']


    def __str__(self):
        return self.name