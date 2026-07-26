from datetime import date, timedelta
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Case, When, IntegerField
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def home(request):
    if request.user.is_authenticated:return redirect('dashboard')
    return render(request,'home.html')
def owned(request,pk): return get_object_or_404(Task,pk=pk,user=request.user)
@login_required
def dashboard(request):
    qs=Task.objects.filter(user=request.user); today=date.today()
    ctx={'total':qs.count(),'pending':qs.exclude(status='completed').count(),'completed':qs.filter(status='completed').count(),'overdue':qs.exclude(status='completed').filter(due_date__lt=today).count(),'today_tasks':qs.filter(due_date=today).order_by('status','-priority')[:6],'recent':qs.order_by('-created_at')[:6]}
    return render(request,'tasks/dashboard.html',ctx)
@login_required
def task_list(request):
    qs=Task.objects.filter(user=request.user); q=request.GET.get('q','').strip(); status=request.GET.get('status',''); priority=request.GET.get('priority',''); category=request.GET.get('category',''); view=request.GET.get('view',''); sort=request.GET.get('sort','due')
    if q: qs=qs.filter(Q(title__icontains=q)|Q(description__icontains=q))
    if status: qs=qs.filter(status=status)
    if priority: qs=qs.filter(priority=priority)
    if category: qs=qs.filter(category=category)
    today=date.today()
    if view=='today': qs=qs.filter(due_date=today)
    elif view=='overdue': qs=qs.exclude(status='completed').filter(due_date__lt=today)
    elif view=='completed': qs=qs.filter(status='completed')
    elif view=='pending': qs=qs.filter(status='pending')
    order={'newest':'-created_at','oldest':'created_at','due':'due_date','priority':'priority'}.get(sort,'due_date')
    if sort=='priority': qs=qs.annotate(priority_order=Case(When(priority='high',then=1),When(priority='medium',then=2),default=3,output_field=IntegerField())).order_by('priority_order','due_date')
    else: qs=qs.order_by(order)
    return render(request,'tasks/task_list.html',{'tasks':qs,'q':q,'status':status,'priority':priority,'category':category,'view':view,'sort':sort,'categories':Task.Category.choices,'priorities':Task.Priority.choices,'statuses':Task.Status.choices})
@login_required
def task_create(request):
    form=TaskForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        task=form.save(commit=False); task.user=request.user; task.save(); messages.success(request,'Task created successfully.'); return redirect('task_list')
    return render(request,'tasks/task_form.html',{'form':form,'page_title':'Add Task'})
@login_required
def task_detail(request,pk): return render(request,'tasks/task_detail.html',{'task':owned(request,pk)})
@login_required
def task_update(request,pk):
    task=owned(request,pk); form=TaskForm(request.POST or None,instance=task)
    if request.method=='POST' and form.is_valid(): form.save(); messages.success(request,'Task updated.'); return redirect('task_detail',pk=pk)
    return render(request,'tasks/task_form.html',{'form':form,'page_title':'Edit Task','task':task})
@login_required
def task_delete(request,pk):
    task=owned(request,pk)
    if request.method=='POST': task.delete(); messages.success(request,'Task deleted.'); return redirect('task_list')
    return render(request,'tasks/task_confirm_delete.html',{'task':task})
@login_required
def task_toggle(request,pk):
    task=owned(request,pk)
    if request.method=='POST': task.status='pending' if task.status=='completed' else 'completed'; task.save(update_fields=['status','updated_at']); messages.success(request,'Task status updated.')
    return redirect(request.POST.get('next') or 'task_list')
def custom_404(request,exception): return render(request,'errors/404.html',status=404)
def custom_403(request,exception): return render(request,'errors/403.html',status=403)
