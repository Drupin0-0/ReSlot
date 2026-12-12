import uuid

from django.conf import settings
from django.db import models

from django.core.validators import MinValueValidator
# Create your models here.
class Business(models.Model):
    name = models.CharField(max_length=100)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    description = models.TextField()
    telephone = models.CharField(max_length=15)
    email = models.EmailField()
    public_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    is_active = models.BooleanField(default=True)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Professional(models.Model):
    name = models.CharField(max_length=100)
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='professionals',
    )
    email = models.EmailField()
    public_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    is_active = models.BooleanField(default=True)
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['business', 'email'],
                name='unique_professional_email_per_business',
            ),
        ]

    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=100)
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='services',
    )
    professionals = models.ManyToManyField(
        Professional,
        related_name='services',
    )
    description = models.TextField(blank=True)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    public_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    is_active = models.BooleanField(default=True)
    date_created = models.DateTimeField(auto_now_add=True)
    duration = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['business', 'name'],
                name='unique_service_name_per_business',
            ),
            models.CheckConstraint(
                condition=models.Q(price__gte=0),
                name='service_price_gte_zero',
            ),
            models.CheckConstraint(
                condition=models.Q(duration__gte=1),
                name='service_duration_gte_one',
            ),
        ]

    def __str__(self):
        return self.name