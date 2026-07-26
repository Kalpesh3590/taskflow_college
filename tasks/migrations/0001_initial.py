# Generated manually for the packaged project
from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    initial=True
    dependencies=[('auth','0012_alter_user_first_name_max_length')]
    operations=[migrations.CreateModel(name='Task',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('title',models.CharField(max_length=160)),('description',models.TextField(blank=True)),('category',models.CharField(choices=[('college','College'),('personal','Personal'),('work','Work'),('health','Health'),('other','Other')],default='college',max_length=20)),('priority',models.CharField(choices=[('low','Low'),('medium','Medium'),('high','High')],default='medium',max_length=10)),('status',models.CharField(choices=[('pending','Pending'),('progress','In Progress'),('completed','Completed')],default='pending',max_length=12)),('due_date',models.DateField(blank=True,null=True)),('due_time',models.TimeField(blank=True,null=True)),('created_at',models.DateTimeField(auto_now_add=True)),('updated_at',models.DateTimeField(auto_now=True)),('user',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='tasks',to='auth.user'))],options={'ordering':['status','due_date','-created_at']})]
