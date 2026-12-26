from django.urls import path

from tasks import views

urlpatterns = [
    path("", views.home),
    path("tasks", views.add),
    path("tasks/<int:task_id>/done", views.toggle),
    path("healthz", views.healthz),
]
