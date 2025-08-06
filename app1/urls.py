from django.urls import path
from . import views

urlpatterns = [
    path('app1/wheel-specifications-create/', views.WheelSpecificationCreateView.as_view(), name='wheel-spec-post'),
    path('app1/wheel-specifications-list/', views.WheelspecificationListView.as_view(), name='wheel-spec-get'),
    path('app1/wheel-specifications-all/', views.WheelSpecificationAllView.as_view(), name='wheel-spec-all'),
    
]