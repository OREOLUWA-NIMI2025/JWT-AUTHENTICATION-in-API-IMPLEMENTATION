from django.urls import path
from .views import TaskAPIView, TaskAPIDetailView


urlpatterns = [
    path("create/", TaskAPIView.as_view(), name="create-task"),
    path("/<slug:slug>/", TaskAPIDetailView.as_view(), name="detail-page")
]







