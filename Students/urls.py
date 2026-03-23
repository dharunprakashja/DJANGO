from django.urls import path,include
from .views import StudentAPI,TaskView,TaskViewByID


urlpatterns = [
    path('details/',StudentAPI.as_view()),
    path('details/<int:student_id>/',StudentAPI.as_view()),
    path('task/',TaskView.as_view()),
    path('task/<int:task_id>/',TaskViewByID.as_view())


    
]