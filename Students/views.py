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

    def put(self, request, pk):
        data = request.data
        try:
            student = Student.objects.get(pk=pk)
            student.name = data.get('name', student.name)
            student.age = data.get('age', student.age)
            student.email = data.get('email', student.email)
            student.save()
            return Response({
                'id': student.id,
                'name': student.name,
                'age': student.age,
                'email': student.email,
                'enrollment_date': student.enrollment_date
            })
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=404)        
        
    def delete(self, request, pk):
        try:
            student = Student.objects.get(pk=pk)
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
            if 'name' in data:
                print("Updating name to:", data['name'])
                student.name = data['name']
            if 'age' in data:
                print("Updating age to:", data['age'])
                student.age = data['age']
            if 'email' in data:
                print("Updating email to:", data['email'])
                student.email = data['email']
            student.update(name=student.name, age=student.age, email=student.email)
            return Response({
                'name': student.name,
                'age': student.age,
                'email': student.email
            })
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=404)