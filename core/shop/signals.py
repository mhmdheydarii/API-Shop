from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from django.db import transaction
from .models import ProductModel

@receiver([post_save, post_delete], sender=ProductModel)
def invalidate_product_cache(sender, instance, **kwargs):

    def clear_cache():
        cache.delete_pattern("product_list:*")
        cache.delete(f"product_detail:{instance.slug}")
        cache.delete("recent_products")
        cache.delete("discounted_products")

    transaction.on_commit(clear_cache)