from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student, Task
from .serializers import Task_Serializer


class StudentAPI(APIView):

    def get(self, request):
        all_student = Student.objects.all()
        student_list = []
        for s in all_student:

            student_dict = {"id": s.id, "name": s.name, "age": s.age}

            student_list.append(student_dict)

        return Response(student_list)

    def post(self, request):
        print(request.data)
        new_student = Student(name=request.data["name"], age=request.data["age"])
        new_student.save()

        return Response("Student Added")

    def patch(self, request, student_id):
        data = Student.objects.filter(id=student_id)
        data.update(name=request.data["name"], age=request.data["age"])
        return Response("Student Updated")

    def delete(self, request, student_id):
        data = Student.objects.filter(id=student_id)
        data.delete()
        return Response("Student Deleted")


class TaskView(APIView):
    def post(self, request):
        new_task = Task_Serializer(data=request.data)
        if new_task.is_valid():
            new_task.save()
            return Response("New Data Added")
        else:
            return Response(new_task.errors)

    def get(self, request):
        all_task = Task.objects.all()
        tasks = Task_Serializer(all_task, many=True).data
        return Response(tasks)


class TaskViewByID(APIView):
    def get(self, request, task_id):
        task = Task.objects.get(id=task_id)
        the_task = Task_Serializer(task).data
        return Response(the_task)
    
    def patch(self,request,task_id):
        task = Task.objects.get(id=task_id)
        update_task = Task_Serializer(task,data = request.data,partial = True)
        if update_task.is_valid():
            update_task.save()
            return Response("Task Updated")
        else:
            return Response(update_task.errors)
        
    def put(self,request,task_id):
        task = Task.objects.get(id = task_id)
        update_task = Task_Serializer(task,data = request.data,partial = True)
        if update_task.is_valid():
            update_task.save()
            return Response("task updated")
        else:
            return Response(update_task.errors)   

    def delete(self,request,task_id):
        task  = Task.objects.get(id=task_id)
        task.delete()
        return Response("Task Deleted")
