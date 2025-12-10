from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
import datetime
from .models import Comment
from .serializers import CommentSerializer

# 3.1. GET '/' - отображает шаблон index.html
def index(request):
    return render(request, 'comments_app/index.html')

# 3.2. GET '/time/' - возвращает текущее время сервера
@api_view(['GET'])
def get_server_time(request):
    current_time = datetime.datetime.now()
    return Response({'time': current_time.isoformat()})

# 3.3. GET '/comment/' - возвращает 10 последних комментариев
@api_view(['GET'])
def get_latest_comments(request):
    latest_comments = Comment.objects.all()[:10] # Получаем последние 10
    serializer = CommentSerializer(latest_comments, many=True)
    return Response(serializer.data)

# 3.4. POST '/comment/save/' - сохраняет новый комментарий
@api_view(['POST'])
def save_comment(request):
    # Время всегда берется с сервера
    server_time = datetime.datetime.now()
    data = request.data.copy()
    data['timestamp'] = server_time.isoformat() # Обновляем время в данных запроса

    serializer = CommentSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
