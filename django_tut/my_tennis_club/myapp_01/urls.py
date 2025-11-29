from django.urls import path
from . import views

urlpatterns=[
   # path('AddClubUser/',views.AddClubUser, name="userview"),
     path('members/', views.AddClubUser.as_view(), name='members'),
]