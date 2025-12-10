from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'), # Главная страница
    path('time/', views.get_server_time, name='get_server_time'), # GET /time/
    path('comment/', views.get_latest_comments, name='get_latest_comments'), # GET /comment/
    path('comment/save/', views.save_comment, name='save_comment'), # POST /comment/save/
]