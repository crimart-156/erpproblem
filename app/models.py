from django.db import models


class Asset(models.Model):
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=50)
    value = models.DecimalField(max_digits=18, decimal_places=2)
    currency = models.CharField(max_length=10, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Contract(models.Model):
    STATUS_CHOICES = [
        ('active', 'Activo'),
        ('terminated', 'Terminado'),
    ]

    asset = models.ForeignKey(
        Asset,
        on_delete=models.PROTECT,
        related_name='contracts',
        db_column='asset_id',
    )
    tenant_name = models.CharField(max_length=255)
    monthly_rent = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    def __str__(self):
        return f'Contrato #{self.id} — {self.asset}'
