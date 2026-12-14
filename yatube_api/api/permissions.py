from rest_framework import permissions


class AuthorOrReadOnly(permissions.BasePermission):
    """Доступ только с токеном, менять запись может только её автор."""

    message = 'Изменение чужого контента запрещено!'

    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user
