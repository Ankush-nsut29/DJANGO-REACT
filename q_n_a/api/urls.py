from django.urls import path
from .views import QuestionListCreateView,AnswerListCreateView


urlpatterns=[
    path("questions/",QuestionListCreateView.as_view()),
    path("answers/",AnswerListCreateView.as_view())
]