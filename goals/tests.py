from django.test import TestCase
from .models import Goal, Milestone
from django.contrib.auth.models import User

class GoalModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.goal = Goal.objects.create(
            user=self.user,
            title='Test Goal',
            description='This is a test goal.',
            target_date='2023-12-31',
            status='active',
            progress_percentage=0
        )

    def test_goal_creation(self):
        self.assertEqual(self.goal.title, 'Test Goal')
        self.assertEqual(self.goal.description, 'This is a test goal.')
        self.assertEqual(self.goal.user.username, 'testuser')

    def test_goal_progress(self):
        self.goal.progress_percentage = 50
        self.goal.save()
        self.assertEqual(self.goal.progress_percentage, 50)

class MilestoneModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.goal = Goal.objects.create(
            user=self.user,
            title='Test Goal',
            description='This is a test goal.',
            target_date='2023-12-31',
            status='active',
            progress_percentage=0
        )
        self.milestone = Milestone.objects.create(
            goal=self.goal,
            title='Test Milestone',
            due_date='2023-11-30',
            completed=False
        )

    def test_milestone_creation(self):
        self.assertEqual(self.milestone.title, 'Test Milestone')
        self.assertFalse(self.milestone.completed)

    def test_mark_milestone_completed(self):
        self.milestone.completed = True
        self.milestone.save()
        self.assertTrue(self.milestone.completed)