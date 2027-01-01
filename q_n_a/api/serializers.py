from rest_framework import serializers
from .models import Question, Answer


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model=Answer
        fields=['id','question','author','body','created_at']


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model=Question
        fields=['id','title','body','author','created_at']
