from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
class Task(models.Model):
    class Category(models.TextChoices):
        COLLEGE='college','College'; PERSONAL='personal','Personal'; WORK='work','Work'; HEALTH='health','Health'; OTHER='other','Other'
    class Priority(models.TextChoices):
        LOW='low','Low'; MEDIUM='medium','Medium'; HIGH='high','High'
    class Status(models.TextChoices):
        PENDING='pending','Pending'; PROGRESS='progress','In Progress'; COMPLETED='completed','Completed'
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='tasks')
    title=models.CharField(max_length=160)
    description=models.TextField(blank=True)
    category=models.CharField(max_length=20,choices=Category.choices,default=Category.COLLEGE)
    priority=models.CharField(max_length=10,choices=Priority.choices,default=Priority.MEDIUM)
    status=models.CharField(max_length=12,choices=Status.choices,default=Status.PENDING)
    due_date=models.DateField(null=True,blank=True)
    due_time=models.TimeField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=['status','due_date','-created_at']
    def __str__(self): return self.title
    def get_absolute_url(self): return reverse('task_detail',args=[self.pk])
