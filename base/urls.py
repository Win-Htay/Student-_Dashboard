from django.urls import path
from . import views 

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('analytics/', views.analytics, name='analytics'),
    path('customers/', views.customers, name='customers'),
    

    path('products/', views.products, name='products'),
    path('category/', views.category, name='category'),
    path('reports/', views.reports, name='reports'),
   
     

    path('orders/', views.orders, name='orders'),
    path('orders/create/', views.create, name='create'),
    path('update/<int:id>/', views.update, name='update'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('orders/view/<int:id>/', views.view, name='view'),



    path('student/', views.student, name='student'),
    path('students/stu_create/', views.stu_create, name='stu_create'),
    path('stu_update/<int:id>/', views.stu_update, name='stu_update'),
    path('stu_delete/<int:id>/', views.stu_delete, name='stu_delete'),
    path('students/view/<int:id>/', views.stu_view, name='stu_view'),


    path('deperment/', views.deperment, name='deperment'),

    path('de_create/', views.de_create, name='de_create'),
    path('de_delete/<int:id>/', views.de_delete, name='de_delete'),
    path('de_update/<int:id>/', views.de_update, name='de_update'),
    path('de_student/<int:id>/', views.de_student, name='de_student'),
    

]
