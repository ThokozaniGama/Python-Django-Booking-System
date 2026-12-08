from django.db import models

# Create the global Item model
class Item(models.Model):

    CATEGORY_CHOICES = [
        ('equipment', 'Equipment'),
        ('furniture', 'Furniture'),
        ('electronics', 'Electronics'),
        ('outdoor_structure', 'Outdoor Structure'),
        ('vehicle', 'Departmental Vehicle'),
        ('other', 'Other'),
    ]

    name = models.CharField(
        max_length=150
    )

    description = models.TextField(
        blank=True
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


# Create campus stock
class CampusStock(models.Model):

    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='campus_stock'
    )

    campus = models.ForeignKey(
        'campuses.Campus',
        on_delete=models.CASCADE,
        related_name='stock'
    )

    quantity = models.PositiveIntegerField(
        default=0
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    # One stock record per item/campus combination.
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['item', 'campus'],
                name='unique_item_per_campus'
            )
        ]

    def __str__(self):
        return f"{self.item.name} - {self.campus.name}"