from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProgramViewSet, ProfessorViewSet, QuestionViewSet, DashboardMetricsView

# Create a router and register our ViewSets
router = DefaultRouter()
router.register(r'programs', ProgramViewSet)
router.register(r'professors', ProfessorViewSet)
router.register(r'questions', QuestionViewSet)

urlpatterns = [
    # API endpoints for CRUD
    path('', include(router.urls)),
    
    # Endpoint for the dashboard overview metrics
    path('metrics/', DashboardMetricsView.as_view(), name='dashboard-metrics'),
]

# Don't forget to include these URLs in your main project urls.py:
# path('api/admin/', include('feedback_admin.urls')),