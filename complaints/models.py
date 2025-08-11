from django.db import models

# Create your models here.
class Complaint(models.Model):
    ISSUE_TYPE = [
        ('plumbing', 'plumbing'),
        ('electrical', 'electrical'),
        ('cleaning', 'cleaning'),
        ('internet', 'internet'),
        ('others', 'others')
    ]
    PRIORITY_LEVEL = [
        ('low', 'low'),
        ('medium', 'medium'),
        ('high', 'high'),
        
    ]
    student_name = models.CharField(max_length=100)
    room_number = models.CharField(max_length=10)
    issue_type = models.CharField(max_length=15, choices=ISSUE_TYPE)
    description = models.TextField()
    photo = models.ImageField(upload_to='complaint_photo/', blank=True, null=True)
    status = models.CharField(max_length=10, default='pending')
    priority = models.CharField(max_length=10, choices=PRIORITY_LEVEL, default='medium')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
       return f"{self.student_name} - {self.issue_type} - {self.status}"
