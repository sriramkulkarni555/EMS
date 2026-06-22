from django.urls import path
from .views import dashboard, delete_enquiry
from .views import dashboard, delete_enquiry, update_enquiry
from django.contrib.auth.views import LoginView, LogoutView


urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('delete/<int:id>/', delete_enquiry, name='delete_enquiry'),
    path('update/<int:id>/', update_enquiry, name='update_enquiry'),
    path(
        'login/',
        LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        LogoutView.as_view(),
        name='logout'
    ),

]