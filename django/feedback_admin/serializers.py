from rest_framework import serializers
from .models import Program, Professor, FeedbackQuestion

# Serializer for Program CRUD
class ProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = Program
        fields = '__all__'

# Serializer for Professor CRUD
class ProfessorSerializer(serializers.ModelSerializer):
    # To display the Program NAME instead of just the ID
    program_name = serializers.CharField(source='program.name', read_only=True) 
    
    class Meta:
        model = Professor
        fields = ['id', 'first_name', 'last_name', 'employee_id', 'program', 'program_name']

# Serializer for Question CRUD
class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeedbackQuestion
        fields = '__all__'