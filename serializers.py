from rest_framework import serializers
from .models import Post
from django.contrib.auth.models import User  # Import User model


class PostSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(
        source='owner.username'
    )  # Display username as read-only field

    class Meta:
        model = Post
        fields = [
            'id',
            'owner',
            'title',
            'content',
            'created_at',
            'updated_at'
        ]  # Include 'owner'

        read_only_fields = ['created_at', 'updated_at']