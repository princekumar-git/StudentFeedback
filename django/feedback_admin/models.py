from django.db import models

# Create your models here.

# 1. Program Model (for adding/removing academic programs)
class Program(models.Model):
    """Represents an academic program (e.g., B.Tech, MBA)."""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

# 2. Professor Model (for adding/removing faculty)
class Professor(models.Model):
    """Represents a faculty member."""
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    employee_id = models.CharField(max_length=20, unique=True)
    # Foreign Key linking Professor to a Program (e.g., the program they primarily teach for)
    program = models.ForeignKey(
        Program, 
        on_delete=models.SET_NULL, # Set program to NULL if program is deleted
        null=True, 
        blank=True
    ) 
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.employee_id})"

# 3. Question Model (for adding/removing feedback questions)
class FeedbackQuestion(models.Model):
    """Represents a question used in the student feedback survey."""
    text = models.TextField()
    category = models.CharField(
        max_length=50, 
        choices=[
            ('Teaching', 'Teaching Methodology'),
            ('Course', 'Course Content'),
            ('Evaluation', 'Evaluation Process'),
        ]
    )
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.text[:50] # Display first 50 characters