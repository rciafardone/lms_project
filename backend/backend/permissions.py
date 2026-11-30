from django.contrib.auth import get_user_model
from rest_framework.permissions import SAFE_METHODS, BasePermission

User = get_user_model()


class IsAdminRole(BasePermission):
    """
    Allows access only to authenticated users with the admin role
    (or Django superusers).
    """

    def has_permission(self, request, view):
        user = request.user
        if user is None or user.is_authenticated is False:
            return False
        if user.is_superuser is True:
            return True
        return user.role == User.Role.ADMIN


class IsTeacherOrAdmin(BasePermission):
    """
    Allows access only to authenticated users with the teacher or admin role
    (or Django superusers).
    """

    def has_permission(self, request, view):
        user = request.user
        if user is None or user.is_authenticated is False:
            return False
        if user.is_superuser is True:
            return True
        return user.role in (User.Role.TEACHER, User.Role.ADMIN)


class IsCourseInstructorOrAdmin(BasePermission):
    """
    Object-level check for modifying or deleting an existing Course.
    Admins can manage any course; teachers can manage courses they instruct.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        user = request.user
        if user is None or user.is_authenticated is False:
            return False
        if user.is_superuser is True or user.role == User.Role.ADMIN:
            return True
        if user.role == User.Role.TEACHER and obj.instructor_id == user.id:
            return True
        return False