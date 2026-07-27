from django.urls import path
from users.views import register, login_user, logout_user, active_user

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login_user, name='login-user'),
    path('logout/', logout_user, name='logout-user'),
    path('activate/<int:user_id>/<str:token>/', active_user)
]
