from django.contrib import messages
from django.contrib.auth import login, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import render, redirect
from .forms import RegisterForm, ProfileForm

def register(request):
    if request.user.is_authenticated: return redirect('dashboard')
    form=RegisterForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        user=form.save(); login(request,user); messages.success(request,'Account created successfully. Welcome to TaskFlow!'); return redirect('dashboard')
    return render(request,'accounts/register.html',{'form':form})
@login_required
def profile(request):
    form=ProfileForm(request.POST or None,instance=request.user)
    if request.method=='POST' and form.is_valid(): form.save(); messages.success(request,'Profile updated.'); return redirect('profile')
    return render(request,'accounts/profile.html',{'form':form})
@login_required
def change_password(request):
    form=PasswordChangeForm(request.user,request.POST or None)
    if request.method=='POST' and form.is_valid():
        user=form.save(); update_session_auth_hash(request,user); messages.success(request,'Password changed successfully.'); return redirect('profile')
    return render(request,'accounts/change_password.html',{'form':form})
