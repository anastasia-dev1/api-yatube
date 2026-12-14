from django.shortcuts import get_object_or_404
from rest_framework import viewsets

from posts.models import Group, Post
from .permissions import AuthorOrReadOnly
from .serializers import CommentSerializer, GroupSerializer, PostSerializer


class AuthorContentViewSet(viewsets.ModelViewSet):
    """Общий класс для постов и комментариев.

    Права одинаковые: читать может любой с токеном,
    изменять и удалять запись может только её автор.
    """

    permission_classes = (AuthorOrReadOnly,)


class PostViewSet(AuthorContentViewSet):
    queryset = Post.objects.select_related('author', 'group')
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer


class CommentViewSet(AuthorContentViewSet):
    serializer_class = CommentSerializer

    def get_post(self):
        return get_object_or_404(Post, pk=self.kwargs['post_id'])

    def get_queryset(self):
        return self.get_post().comments.select_related('author')

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, post=self.get_post())
