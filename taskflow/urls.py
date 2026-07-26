from django.contrib import admin
from django.urls import include, path
from tasks.views import home
urlpatterns=[
 path('admin/',admin.site.urls), path('',home,name='home'),
 path('accounts/',include('accounts.urls')), path('accounts/',include('django.contrib.auth.urls')),
 path('',include('tasks.urls')),
]
handler404='tasks.views.custom_404'; handler403='tasks.views.custom_403'
