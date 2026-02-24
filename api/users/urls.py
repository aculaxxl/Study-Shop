from django.urls import path
from .views import RegisterView, LoginView, MeView, GoogleLogin

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('me/', MeView.as_view(), name = 'me'),
    path('auth/google/', GoogleLogin.as_view(), name='google_login'),
]