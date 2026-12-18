from rest_framework import serializers
from .models import Learner, Teacher, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "full_name", "role", "is_active"]


class LearnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Learner
        fields = ["learner_id", "name", "email", "subject", "grade_level", "created_at"]


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ["teacher_id", "name", "email", "department", "role", "created_at"]
