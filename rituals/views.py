from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Quest, Task
from .forms import QuestForm, TaskForm


def home(request):
    """Public landing page"""
    if request.user.is_authenticated:
        quests = Quest.objects.filter(user=request.user)
        return render(request, 'rituals/home.html', {'quests': quests})
    return render(request, 'rituals/home.html')


@login_required
def create_quest(request):
    if request.method == 'POST':
        form = QuestForm(request.POST)
        if form.is_valid():
            quest = form.save(commit=False)
            quest.user = request.user
            quest.save()
            messages.success(request, f"🌟 A new quest has been forged!")
            return redirect('rituals:quest_detail', pk=quest.pk)
    else:
        form = QuestForm()
    return render(request, 'rituals/create_quest.html', {'form': form})


def quest_detail(request, pk):
    quest = get_object_or_404(Quest, pk=pk)
    tasks = quest.tasks.all()

    if request.method == 'POST':
        task_form = TaskForm(request.POST)
        if task_form.is_valid():
            task = task_form.save(commit=False)
            task.quest = quest
            task.order = tasks.count() + 1
            task.save()
            messages.success(request, "📜 Ritual task added to your quest.")
            return redirect('rituals:quest_detail', pk=quest.pk)
    else:
        task_form = TaskForm()

    return render(request, 'rituals/quest_detail.html', {
        'quest': quest,
        'tasks': tasks,
        'task_form': task_form,
    })


@login_required
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()

    # Check if all tasks are complete
    quest = task.quest
    if quest.tasks.count() > 0 and quest.tasks.filter(completed=False).count() == 0:
        quest.completed = True
        quest.save()
        messages.success(request, "✨ Quest complete! All rituals fulfilled!")

    return redirect('rituals:quest_detail', pk=quest.pk)


@login_required
def delete_quest(request, pk):
    quest = get_object_or_404(Quest, pk=pk, user=request.user)
    quest.delete()
    messages.info(request, "Quest has been released to the void.")
    return redirect('rituals:home')