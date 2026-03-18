from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Goal, Milestone
from .forms import GoalForm, MilestoneForm

def goal_list(request):
    # You can add logic to fetch goals here later
    return render(request, 'dashboard.html')

@login_required
def dashboard(request):
    goals = Goal.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'goals': goals})

@login_required
def create_goal(request):
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user
            goal.save()
            return redirect('dashboard')
    else:
        form = GoalForm()
    return render(request, 'goal_create.html', {'form': form})

@login_required
def goal_detail(request, id):
    goal = get_object_or_404(Goal, id=id, user=request.user)
    milestones = Milestone.objects.filter(goal=goal)
    return render(request, 'goal_detail.html', {'goal': goal, 'milestones': milestones})

@login_required
def add_milestone(request, id):
    goal = get_object_or_404(Goal, id=id, user=request.user)
    if request.method == 'POST':
        form = MilestoneForm(request.POST)
        if form.is_valid():
            milestone = form.save(commit=False)
            milestone.goal = goal
            milestone.save()
            return redirect('goal_detail', id=goal.id)
    else:
        form = MilestoneForm()
    return render(request, 'milestone_add.html', {'form': form, 'goal': goal})

@login_required
def complete_milestone(request, id):
    milestone = get_object_or_404(Milestone, id=id)
    if request.method == 'POST':
        milestone.completed = True
        milestone.save()
    return redirect('goal_detail', id=milestone.goal.id)