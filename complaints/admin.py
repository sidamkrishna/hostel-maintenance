from django.contrib import admin
from .models import Complaint
from django.utils.html import format_html

class ComplaintAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'room_number', 'issue_type', 'status', 'priority', 'image_preview']
    search_fields = ['student_name']
    list_filter = ['priority', 'status', 'issue_type']
    
    def image_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" width="80" />', obj.photo.url)
        return "No image"
    
    image_preview.short_description = 'Photo'

admin.site.register(Complaint, ComplaintAdmin)