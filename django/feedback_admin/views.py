from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Program, Professor, FeedbackQuestion
from .serializers import ProgramSerializer, ProfessorSerializer, QuestionSerializer
from rest_framework.permissions import IsAdminUser # Ensure only admins can access

# ViewSet for Program CRUD operations
class ProgramViewSet(viewsets.ModelViewSet):
    queryset = Program.objects.all()
    serializer_class = ProgramSerializer
    permission_classes = [IsAdminUser] # Restrict access to admin users

# ViewSet for Professor CRUD operations
class ProfessorViewSet(viewsets.ModelViewSet):
    queryset = Professor.objects.select_related('program').all() # Optimize lookup
    serializer_class = ProfessorSerializer
    permission_classes = [IsAdminUser]

# ViewSet for Feedback Question CRUD operations
class QuestionViewSet(viewsets.ModelViewSet):
    queryset = FeedbackQuestion.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [IsAdminUser]

# Optional: View for Dashboard Metrics (Read-only)
from rest_framework.views import APIView
from rest_framework.response import Response

class DashboardMetricsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request, format=None):
        data = {
            'total_programs': Program.objects.filter(is_active=True).count(),
            'total_professors': Professor.objects.count(),
            'active_questions': FeedbackQuestion.objects.filter(is_active=True).count(),
            # Placeholder for feedback received, assuming a FeedbackSubmission model exists
            'feedback_received': 120, 
        }
        return Response(data)