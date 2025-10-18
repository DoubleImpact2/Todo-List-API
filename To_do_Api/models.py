from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    checked = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    

    @property
    def status(self):
        return 'Completed' if self.checked else 'Pending'
    
    def __str__(self):
        return self.title