from django.shortcuts import get_object_or_404, render
from .serializers import TaskSerializer
from rest_framework.views import APIView
from .models import Task
from rest_framework import status
from rest_framework.response import Response
# Create your views here.


class TaskAPIView(APIView):

    def get(self, request):
        all_tasks = Task.objects.all()
        serializers = TaskSerializer(all_tasks, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        create_task = TaskSerializer(data=request.data)
        create_task.is_valid(raise_exception=True)
        create_task.save()
        return Response('succesfully created', status=status.HTTP_201_CREATED)


class TaskAPIDetailView(APIView):
    def get(self, request, slug):
        task = get_object_or_404(Task, slug=slug)
        serializer = TaskSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put (self, request, slug):
        update_task = get_object_or_404(Task, slug=slug)
        serializer = TaskSerializer(update_task, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)

    def delete(self, request, slug):
        delete_task=get_object_or_404(Task, slug=slug)
        delete_task.delete()
        return Response('succesfully deleted', status=status.HTTP_204_NO_CONTENT)

class TaskAsCompleted(APIView):
    # def get(self, request, slug):
        # task=get_object_or_404(Task, request.data, slug=slug)
        # if task.is_completed == True:
            # return Response("successs":"you've already completed it", status=status.HTTP_200_OK)
        # else:
            # task.is_completed = True
            # task.save()
            # return Response("successs":"task has been completed", status=status.HTTP_200_OK)
        # 
    def get(self, request, slug):
        task = Task.objects.get(slug=slug)
        if not task.is_completed:
            task.is_completed = True
            task.save()
            return Response({"success": "Task has been marked as completed"}, status=status.HTTP_200_OK)
        return Response({'successs':"you've already completed it"}, status=status.HTTP_200_OK)
