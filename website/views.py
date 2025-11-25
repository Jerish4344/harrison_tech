from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import (
    Service, TeamMember, Testimonial, Project,
    ContactMessage, Newsletter, CompanyInfo, Statistic
)


def home(request):
    """Homepage view"""
    context = {
        'services': Service.objects.filter(is_active=True)[:6],
        'team_members': TeamMember.objects.filter(is_active=True)[:4],
        'testimonials': Testimonial.objects.filter(is_active=True)[:6],
        'projects': Project.objects.filter(is_active=True, is_featured=True)[:6],
        'statistics': Statistic.objects.filter(is_active=True),
        'company_info': CompanyInfo.objects.first(),
    }
    return render(request, 'home.html', context)


def about(request):
    """About page view"""
    context = {
        'team_members': TeamMember.objects.filter(is_active=True),
        'statistics': Statistic.objects.filter(is_active=True),
        'company_info': CompanyInfo.objects.first(),
    }
    return render(request, 'about.html', context)


def services(request):
    """Services page view"""
    context = {
        'services': Service.objects.filter(is_active=True),
        'company_info': CompanyInfo.objects.first(),
    }
    return render(request, 'services.html', context)


def projects_view(request):
    """Projects/Portfolio page view"""
    projects = Project.objects.filter(is_active=True)
    
    # Process technologies string into list for each project
    for project in projects:
        if project.technologies:
            project.tech_list = [tech.strip() for tech in project.technologies.split(',')]
        else:
            project.tech_list = []
    
    context = {
        'projects': projects,
        'company_info': CompanyInfo.objects.first(),
    }
    return render(request, 'projects.html', context)


def contact(request):
    """Contact page view"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        
        messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
        return redirect('contact')
    
    context = {
        'company_info': CompanyInfo.objects.first(),
    }
    return render(request, 'contact.html', context)


def newsletter_subscribe(request):
    """Newsletter subscription via AJAX"""
    if request.method == 'POST':
        email = request.POST.get('email')
        
        if Newsletter.objects.filter(email=email).exists():
            return JsonResponse({'success': False, 'message': 'You are already subscribed!'})
        
        Newsletter.objects.create(email=email)
        return JsonResponse({'success': True, 'message': 'Successfully subscribed to our newsletter!'})
    
    return JsonResponse({'success': False, 'message': 'Invalid request'})
