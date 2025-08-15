from rest_framework import viewsets
from rest_framework.pagination import CursorPagination
from .models import Poll
from .serializers import PollSerializer

class PollPagination(CursorPagination):
  page_size=1
  ordering='id'

class PollViewSet(viewsets.ModelViewSet):
    queryset = Poll.objects.all()
    serializer_class = PollSerializer
    pagination_class = PollPagination
