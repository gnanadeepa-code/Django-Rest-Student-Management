from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student

class StudentAPI(APIView):
    def get(self, request):
        students = Student.objects.all().values('id', 'name', 'age', 'email', 'enrollment_date')
        return Response(list(students))
    
    def post(self, request):
        data = request.data
        student = Student.objects.create(
            name=data.get('name'),
            age=data.get('age'),
            email=data.get('email')
        )
        return Response({
            'id': student.id,
            'name': student.name,
            'age': student.age,
            'email': student.email,
            'enrollment_date': student.enrollment_date
        }) 

    def delete(self, request, student_id):
        try:
            student = Student.objects.get(id=student_id)
            student.delete()
            return Response({'message': 'Student deleted successfully'})
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=404) 
    
    def patch(self, request, student_id):
        data = request.data
        print("PATCH request data:", data)
        try:
            print("Looking for student with ID:", student_id)
            student = Student.objects.filter(id=student_id)
            print("Student query result:", student)
            student.update(name=data['name'], age=data['age'], email=data['email'])
            return Response("{'message': 'Student updated successfully'}")
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=404)
        
    def put(self, request, student_id):
        data = request.data
        try:
            student = Student.objects.get(id=student_id)
            student.name = data['name']
            student.age = data['age']
            student.email = data['email']
            student.save()
            return Response({'message': 'Student updated successfully'})
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=404)