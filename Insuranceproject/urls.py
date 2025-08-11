"""Insuranceproject URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from insuranceapp.views import *

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', index, name="index"),
    path('dashboard/', dashboard, name="dashboard"),
    path('user_dashboard/', user_dashboard, name="user_dashboard"),
    path('admin_login/', admin_login, name="admin_login"),
    path('logout_admin/', logout_admin, name="logout_admin"),
    path('logout_user/', logout_user, name="logout_user"),
    path('user_change_password/', user_change_password, name="user_change_password"),
    path('admin_change_password/', admin_change_password, name="admin_change_password"),
    path('user_profile/', user_profile, name="user_profile"),
    path('user_login/', user_login, name="user_login"),
    path('user_registration/', user_registration, name="user_registration"),
    path('add_category/', add_category, name="add_category"),
    path('edit_category/<int:pid>/', add_category, name="edit_category"),
    path('delete_category/<int:pid>/', delete_category, name="delete_category"),
    path('view_category/', view_category, name="view_category"),
    path('add_subcategory/', add_subcategory, name="add_subcategory"),
    path('edit_subcategory/<int:pid>/', add_subcategory, name="edit_subcategory"),
    path('delete_subcategory/<int:pid>/', delete_subcategory, name="delete_subcategory"),
    path('view_subcategory/', view_subcategory, name="view_subcategory"),
    path('add_policy/', add_policy, name="add_policy"),
    path('edit_policy/<int:pid>/', add_policy, name="edit_policy"),
    path('delete_policy/<int:pid>/', delete_policy, name="delete_policy"),
    path('apply-insurance/<int:pid>/', apply_insurance, name="apply_insurance"),
    path('view_policy/', view_policy, name="view_policy"),
    path('user_insurance_apply/', user_insurance_apply, name="user_insurance_apply"),
    path('apply/', apply, name="apply"),
    path('subcategory/', subcategory, name="subcategory"),
    path('user_add_ticket/', user_add_ticket, name="user_add_ticket"),
    path('user_edit_ticket/<int:pid>/', user_add_ticket, name="user_edit_ticket"),
    path('delete_ticke/<int:pid>/', delete_ticke, name="delete_ticke"),
    path('ticket_detail/<int:pid>/', ticket_detail, name="ticket_detail"),
    path('delete_user/<int:pid>/', delete_user, name="delete_user"),
    path('change-policy-status/<int:pid>/', change_policy_status, name="change_policy_status"),
    path('user_view_ticket/', user_view_ticket, name="user_view_ticket"),
    path('reg_user/', reg_user, name="reg_user"),
    path('all_policy/', all_policy, name="all_policy"),
    path('ticketlist/', ticketlist, name="ticketlist"),
    path('ticket_detail/<int:pid>/', ticket_detail, name="ticket_detail"),

]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
