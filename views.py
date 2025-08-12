from rest_framework import permissions, viewsets # type: ignore
from .models import Post, Comment, Category, Profile
from .serializers import PostSerializer, CommentSerializer, CategorySerializer, ProfileSerializer

class IsInGroup(permissions.BasePermission):
    group_name = None
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.groups.filter(name=self.group_name).exists()

class IsEditor(IsInGroup):
    group_name = 'editors'

class IsModerator(IsInGroup):
    group_name = 'moderators'

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsEditor]

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsModerator]

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
