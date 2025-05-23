from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import BookSerializer
from .models import Book

# Create your views here.


# @api_view(['GET'])
@api_view()
def book_list(request):
    articles = Book.objects.all()
    serializer = BookSerializer(articles, many=True)
    return Response(serializer.data)
