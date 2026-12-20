from django.contrib import admin

from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "phone", "prestation", "pickup_address",
                    "delivery_address", "delivery_date", "handled", "created_at")
    list_filter = ("handled", "prestation", "delivery_date", "created_at")
    list_editable = ("handled",)
    search_fields = ("last_name", "first_name", "email", "phone", "pickup_address", "delivery_address")
    date_hierarchy = "created_at"
