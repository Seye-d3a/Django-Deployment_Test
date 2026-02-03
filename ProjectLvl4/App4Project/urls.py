from django.urls import path
from App4Project import views

#TEMPLATE TAGGING
app_name = 'App4Project'        #this will allow us to use template tagging. Telling Django to look under the App4Project Application and find the urls that matches

urlpatterns = [
    path('relative/', views.relative,name='relative'),
    path('other/',views.other,name='other'),
]