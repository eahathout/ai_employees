from django.contrib import admin
from .models import Order, RefundRequest, Product

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    
    list_display = ('name', 'price', 'category', 'in_stock', 'created_at', 'updated_at')
    list_filter = ('category', 'in_stock')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'product_name', 'quantity', 'status', 'created_at', 'updated_at')
    list_filter = ('status',)
    search_fields = ('user__username', 'product_name')
    ordering = ('-created_at',)
    
class RefundRequestAdmin(admin.ModelAdmin):
    list_display = ('order', 'reason', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('order__user__username', 'reason')
    ordering = ('-created_at',)

admin.site.register(Order, OrderAdmin)
admin.site.register(RefundRequest, RefundRequestAdmin)
admin.site.register(Product, ProductAdmin)
