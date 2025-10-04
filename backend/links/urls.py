from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileViewSet, LinkViewSet, home

router = DefaultRouter()
router.register('profiles', ProfileViewSet)
router.register('links', LinkViewSet)

urlpatterns = [
    path('', home, name='home'), 
]

urlpatterns += router.urls
