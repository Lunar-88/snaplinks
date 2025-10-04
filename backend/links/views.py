from django.http import HttpResponse
from rest_framework import viewsets
from .models import Profile, Link
from .serializers import ProfileSerializer, LinkSerializer

def home(request):
    return HttpResponse("Welcome to SnapLinks!")

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

class LinkViewSet(viewsets.ModelViewSet):
    queryset = Link.objects.all()
    serializer_class = LinkSerializer

