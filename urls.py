from rest_framework.routers import DefaultRouter # type: ignore
from .views import PostViewSet, CommentViewSet, CategoryViewSet, ProfileViewSet
from django.urls import path, include # type: ignore

router = DefaultRouter()
router.register('posts', PostViewSet)
router.register('comments', CommentViewSet)
router.register('categories', CategoryViewSet)
router.register('profiles', ProfileViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
