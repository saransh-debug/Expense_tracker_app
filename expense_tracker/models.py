from django.db import models
import uuid
# Create your models here.


class base(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4 , unique=True , primary_key=True )
    added_on = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    
    class Meta:
        abstract = True
        
        
class tracker(base):
    task_name = models.TextField(max_length=50)
    expense = models.IntegerField()
    
    def __str__(self):
        return self.task_name
        
    def is_negative(self):
        return self.expense <=0