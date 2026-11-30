from django.contrib.auth import get_user_model
from django.db import IntegrityError
from rest_framework import mixins, status, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Course, Enrollment
from .permissions import IsAdminRole, IsCourseInstructorOrAdmin, IsTeacherOrAdmin
from .serializers import CourseSerializer, EnrollmentSerializer, UserSerializer

User = get_user_model()


class CourseViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer

    def get_queryset(self):
        queryset = Course.objects.select_related("instructor").order_by("-created_at")
        user = self.request.user

        if user is None or user.is_authenticated is False:
            return queryset.filter(is_active=True)

        if user.is_superuser is True or user.role == User.Role.ADMIN:
            return queryset

        if user.role == User.Role.TEACHER:
            return queryset

        # Students browse available active courses
        return queryset.filter(is_active=True)

    def get_permissions(self):
        if self.action in ("create",):
            permission_classes = [IsTeacherOrAdmin]
        elif self.action in ("update", "partial_update", "destroy"):
            permission_classes = [IsCourseInstructorOrAdmin]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)


class EnrollmentViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        base_queryset = Enrollment.objects.select_related(
            "student",
            "course",
            "course__instructor",
        ).order_by("-enrolled_at")

        if user.is_superuser is True or user.role == User.Role.ADMIN:
            return base_queryset

        # Students see all courses they enrolled in, even if a course is now inactive
        return base_queryset.filter(student=user)

    def create(self, request, *args, **kwargs):
        user = request.user
        if user.role != User.Role.STUDENT and user.is_superuser is False:
            return Response(
                {"detail": "Only students can enroll in courses."},
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course = serializer.validated_data["course"]

        if course.is_active is False:
            raise ValidationError(
                {"course": "Cannot enroll in an inactive course."}
            )

        try:
            enrollment = serializer.save(student=user)
        except IntegrityError:
            raise ValidationError(
                {"course": "You are already enrolled in this course."}
            )

        headers = self.get_success_headers(serializer.data)
        output_serializer = self.get_serializer(enrollment)
        return Response(
            output_serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers,
        )


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by("id")
    serializer_class = UserSerializer
    permission_classes = [IsAdminRole]