
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ContactForm, ProfileForm, ProjectForm
from .models import Profile, Project, Skill, Contact


# ==========================================
# PUBLIC WEBSITE
# ==========================================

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
    profile = Profile.objects.first()

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your message has been sent successfully!'
            )
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'portfolio/contact.html', {
        'profile': profile,
        'form': form,
    })


# ==========================================
# LOGIN / LOGOUT
# ==========================================

def dashboard_login(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        error = 'Username বা Password ভুল!'

    return render(
        request,
        'portfolio/dashboard/login.html',
        {'error': error}
    )


@login_required(login_url='dashboard_login')
def dashboard_logout(request):

    if request.method == 'POST':
        logout(request)
        return redirect('dashboard_login')

    return redirect('dashboard')


# ==========================================
# DASHBOARD HOME
# ==========================================

@login_required(login_url='dashboard_login')
def dashboard(request):

    context = {
        'projects_count': Project.objects.count(),
        'skills_count': Skill.objects.count(),
        'messages_count': Contact.objects.count(),
        'recent_messages': Contact.objects.order_by('-created_at')[:5],
        'has_profile': Profile.objects.exists(),
    }

    return render(
        request,
        'portfolio/dashboard/dashboard.html',
        context
    )


# ==========================================
# PROFILE MANAGEMENT
# ==========================================

@login_required(login_url='dashboard_login')
def profile_edit(request):

    profile = Profile.objects.first()

    # Create an empty profile if one does not exist
    if profile is None:
        profile = Profile()

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            messages.success(
                request,
                'Profile updated successfully!'
            )

            return redirect('profile_edit')

        else:
            messages.error(
                request,
                'Please correct the errors below.'
            )

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'portfolio/dashboard/profile_edit.html',
        {'form': form}
    )


# ==========================================
# PROJECT MANAGEMENT
# ==========================================

@login_required(login_url='dashboard_login')
def project_list(request):

    projects = Project.objects.all().order_by('-created_at')

    return render(
        request,
        'portfolio/dashboard/project_list.html',
        {'projects': projects}
    )


@login_required(login_url='dashboard_login')
def project_add(request):

    if request.method == 'POST':

        form = ProjectForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Project added successfully!'
            )

            return redirect('project_list')

    else:
        form = ProjectForm()

    return render(
        request,
        'portfolio/dashboard/project_form.html',
        {
            'form': form,
            'action': 'Add'
        }
    )


@login_required(login_url='dashboard_login')
def project_edit(request, pk):

    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':

        form = ProjectForm(
            request.POST,
            request.FILES,
            instance=project
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Project updated successfully!'
            )

            return redirect('project_list')

    else:
        form = ProjectForm(instance=project)

    return render(
        request,
        'portfolio/dashboard/project_form.html',
        {
            'form': form,
            'action': 'Edit'
        }
    )


@login_required(login_url='dashboard_login')
def project_delete(request, pk):

    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':
        project.delete()

        messages.success(
            request,
            'Project deleted successfully!'
        )

    return redirect('project_list')


# ==========================================
# SKILL MANAGEMENT
# ==========================================

@login_required(login_url='dashboard_login')
def skill_list(request):

    skills = Skill.objects.all()

    return render(
        request,
        'portfolio/dashboard/skill_list.html',
        {'skills': skills}
    )


@login_required(login_url='dashboard_login')
def skill_add(request):

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        level = request.POST.get('level', 50)

        if name:

            try:
                level = int(level)
            except (ValueError, TypeError):
                level = 50

            level = max(0, min(level, 100))

            Skill.objects.create(
                name=name,
                level=level
            )

            messages.success(
                request,
                'Skill added successfully!'
            )

        return redirect('skill_list')

    return redirect('skill_list')


@login_required(login_url='dashboard_login')
def skill_delete(request, pk):

    skill = get_object_or_404(Skill, pk=pk)

    if request.method == 'POST':
        skill.delete()

        messages.success(
            request,
            'Skill deleted successfully!'
        )

    return redirect('skill_list')


# ==========================================
# MESSAGE MANAGEMENT
# ==========================================

@login_required(login_url='dashboard_login')
def message_list(request):

    messages_list = Contact.objects.all().order_by('-created_at')

    return render(
        request,
        'portfolio/dashboard/messages_list.html',
        {'messages_list': messages_list}
    )


@login_required(login_url='dashboard_login')
def message_delete(request, pk):

    msg = get_object_or_404(Contact, pk=pk)

    if request.method == 'POST':
        msg.delete()

        messages.success(
            request,
            'Message deleted successfully!'
        )

    return redirect('message_list')


# ==========================================
# PROJECT DETAILS
# ==========================================

def project_detail(request, pk):

    project = get_object_or_404(Project, pk=pk)

    return render(
        request,
        'portfolio/project_detail.html',
        {'project': project}
    )
