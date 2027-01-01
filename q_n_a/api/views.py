from django.shortcuts import render
from rest_framework import generics
from .models import Answer,Question
from .serializers import QuestionSerializer,AnswerSerializer


class QuestionListCreateView(generics.ListCreateAPIView):
    queryset=Question.objects.all()
    serializer_class=QuestionSerializer


class AnswerListCreateView(generics.ListCreateAPIView):
    queryset=Answer.objects.all()
    serializer_class=AnswerSerializer
