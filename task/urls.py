from django.urls import path
from .views import TaskAPIView, TaskAPIDetailView, TaskAsCompleted
from rest_framework_simplejwt.views import(
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("all/", TaskAPIView.as_view(), name="create-task"),
    path("<slug:slug>/", TaskAPIDetailView.as_view(), name="detail-page"),
    path("<slug:slug>/complete/", TaskAsCompleted.as_view(), name="mark-has-completed"),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  #you are obtainig both access token and refresh token/ access token expire early
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh')

]