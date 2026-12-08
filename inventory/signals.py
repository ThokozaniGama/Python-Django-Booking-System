from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Item, CampusStock
from campuses.models import Campus


# Automatic stock creation
@receiver(post_save, sender=Item)
def create_stock_for_all_campuses(
    sender,
    instance,
    created,
    **kwargs
):
    # When an Executive adds an Item, all campuses automatically receive a stock record.
    if created:
        campuses = Campus.objects.all()

        for campus in campuses:
            CampusStock.objects.create(
                item=instance,
                campus=campus,
                quantity=0
            )