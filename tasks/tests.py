from datetime import date
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Task
class TaskFlowTests(TestCase):
    def setUp(self):
        self.a=User.objects.create_user('alice','alice@example.com','strong-pass-123')
        self.b=User.objects.create_user('bob','bob@example.com','strong-pass-123')
        self.task=Task.objects.create(user=self.a,title='Private task',due_date=date.today())
    def test_login_required(self): self.assertEqual(self.client.get(reverse('dashboard')).status_code,302)
    def test_create_task(self):
        self.client.login(username='alice',password='strong-pass-123')
        r=self.client.post(reverse('task_create'),{'title':'New','category':'college','priority':'high','status':'pending','due_date':'','due_time':''})
        self.assertRedirects(r,reverse('task_list')); self.assertTrue(Task.objects.filter(user=self.a,title='New').exists())
    def test_user_cannot_see_other_task(self):
        self.client.login(username='bob',password='strong-pass-123')
        self.assertEqual(self.client.get(reverse('task_detail',args=[self.task.pk])).status_code,404)
    def test_toggle(self):
        self.client.login(username='alice',password='strong-pass-123'); self.client.post(reverse('task_toggle',args=[self.task.pk])); self.task.refresh_from_db(); self.assertEqual(self.task.status,'completed')
