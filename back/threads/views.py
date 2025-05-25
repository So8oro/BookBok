# threads/views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Thread
from .serializers import ThreadSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_thread(request):
    serializer = ThreadSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def thread_detail(request, thread_id):
    try:
        thread = Thread.objects.get(id=thread_id)
        serializer = ThreadSerializer(thread)
        return Response(serializer.data)
    except Thread.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_thread(request, thread_id):
    try:
        thread = Thread.objects.get(id=thread_id)
        if thread.user != request.user:
            return Response({'detail': '권한이 없습니다.'}, status=status.HTTP_403_FORBIDDEN)
        thread.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except Thread.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def thread_list(request):
    threads = Thread.objects.all().order_by('-created_at')
    serializer = ThreadSerializer(threads, many=True)
    return Response(serializer.data)