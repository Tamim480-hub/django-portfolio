from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.shortcuts import render, get_object_or_404

from .forms import ContactForm, ProfileForm, ProjectForm
from .models import Profile, Project, Skill, Contact


# ============ PUBLIC ============
def home(request):
    profile = Profile.objects.first()
    projects = Project.objects.all().order_by('-created_at')
    skills = Skill.objects.all()
    return render(request, 'portfolio/home.html', {
        'profile': profile,
        'projects': projects,
        'skills': skills,
    })


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Message sent!')
            return redirect('home')
    else:
        form = ContactForm()
    return render(request, 'portfolio/contact.html', {'form': form})


# ============ LOGIN / LOGOUT ============
def dashboard_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Username বা Password ভুল!'

    return render(request, 'portfolio/dashboard/login.html', {'error': error})


def dashboard_logout(request):
    logout(request)
    return redirect('dashboard_login')


# ============ DASHBOARD HOME ============
@login_required(login_url='dashboard_login')
def dashboard(request):
    return render(request, 'portfolio/dashboard/dashboard.html', {
        'projects_count': Project.objects.count(),
        'skills_count': Skill.objects.count(),
        'messages_count': Contact.objects.count(),
        'recent_messages': Contact.objects.order_by('-created_at')[:5],
        'has_profile': Profile.objects.exists(),
    })


# ============ PROFILE ============
@login_required(login_url='dashboard_login')
def profile_edit(request):
    profile = Profile.objects.first()
    if not profile:
        profile = Profile()

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Profile saved!')
            return redirect('dashboard')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'portfolio/dashboard/profile_edit.html', {'form': form})


# ============ PROJECTS ============
@login_required(login_url='dashboard_login')
def project_list(request):
    return render(request, 'portfolio/dashboard/project_list.html', {
        'projects': Project.objects.all().order_by('-created_at')
    })


@login_required(login_url='dashboard_login')
def project_add(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Project added!')
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'portfolio/dashboard/project_form.html', {'form': form, 'action': 'Add'})


@login_required(login_url='dashboard_login')
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Project updated!')
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'portfolio/dashboard/project_form.html', {'form': form, 'action': 'Edit'})


@login_required(login_url='dashboard_login')
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        messages.success(request, '🗑️ Project deleted!')
    return redirect('project_list')


# ============ SKILLS ============
@login_required(login_url='dashboard_login')
def skill_list(request):
    return render(request, 'portfolio/dashboard/skill_list.html', {
        'skills': Skill.objects.all()
    })


@login_required(login_url='dashboard_login')
def skill_add(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        level = request.POST.get('level', 50)
        if name:
            Skill.objects.create(name=name, level=level)
            messages.success(request, '✅ Skill added!')
        return redirect('skill_list')
    return render(request, 'portfolio/dashboard/skill_list.html', {'skills': Skill.objects.all()})


@login_required(login_url='dashboard_login')
def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == 'POST':
        skill.delete()
        messages.success(request, '🗑️ Skill deleted!')
    return redirect('skill_list')


# ============ MESSAGES ============
@login_required(login_url='dashboard_login')
def message_list(request):
    return render(request, 'portfolio/dashboard/messages_list.html', {
        'messages_list': Contact.objects.all().order_by('-created_at')
    })


@login_required(login_url='dashboard_login')
def message_delete(request, pk):
    msg = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        msg.delete()
        messages.success(request, '🗑️ Message deleted!')
    return redirect('message_list')



def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    # তোমার প্রয়োজন হলে অন্যান্য ডেটাও পাঠাতে পারো
    return render(request, 'portfolio/project_detail.html', {'project': project})