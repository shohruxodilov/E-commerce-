from rest_framework import permissions




class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'


class IsCustomer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'customer'


class IsOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
# obj is expected to have a `user` attribute or to be a User instance
        if hasattr(obj, 'user'):
            return obj.user == request.user or request.user.role == 'admin'
        return obj == request.user or request.user.role == 'admin'