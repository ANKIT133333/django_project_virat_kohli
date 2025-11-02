from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "price", "old_price", "rating", "reviews_count", "created_at")
    list_filter = ("created_at", "updated_at")
    search_fields = ("name", "sku")
    ordering = ("-created_at",)
    
    fieldsets = (
        ("Basic Info", {
            "fields": ("name", "sku", "description", "image")
        }),
        ("Pricing", {
            "fields": ("price", "old_price")
        }),
        ("Reviews", {
            "fields": ("rating", "reviews_count")
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
    readonly_fields = ("created_at", "updated_at")
