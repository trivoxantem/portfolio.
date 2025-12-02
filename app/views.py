from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_http_methods
from django.contrib import messages
import json

from .models import Project, Skill, Experience, Education, ContactMessage


def index(request):
	"""Render the main portfolio page with context:
	Projects, Skills grouped by category, Experience and Education.
	The template (`web/portfolio.html`) can consume these variables if you choose to
	render dynamic content in the future.
	"""
	projects = Project.objects.all().order_by('order', '-created_at')
	skills = Skill.objects.all().order_by('name')
	skills_by_category = {}
	for s in skills:
		skills_by_category.setdefault(s.category, []).append(s)

	experiences = Experience.objects.all().order_by('order', '-start_date')
	education = Education.objects.all().order_by('order', '-start_date')

	context = {
		'projects': projects,
		'skills_by_category': skills_by_category,
		'experiences': experiences,
		'education': education,
	}

	return render(request, 'portfolio.html', context)


@require_http_methods(["POST"])
def contact(request):
	"""Accept contact submissions either as form-encoded POST (regular form)
	or JSON (AJAX). Save to ContactMessage and return JSON for AJAX or redirect
	back to the referring page with a flash message for regular forms.
	"""
	# Support JSON body or standard form POST
	name = email = message_text = None

	content_type = request.content_type or ''
	try:
		if 'application/json' in content_type:
			payload = json.loads(request.body.decode('utf-8') or '{}')
			name = payload.get('name')
			email = payload.get('email')
			message_text = payload.get('message')
		else:
			name = request.POST.get('name')
			email = request.POST.get('email')
			message_text = request.POST.get('message')
	except Exception:
		return HttpResponseBadRequest('Invalid request payload')

	if not (name and email and message_text):
		# Return JSON error for AJAX, otherwise set message and redirect
		if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in content_type:
			return JsonResponse({'status': 'error', 'message': 'Please provide name, email, and message'}, status=400)
		messages.error(request, 'Please fill in all fields.')
		return redirect(request.META.get('HTTP_REFERER', '/') + '#contact')

	ContactMessage.objects.create(name=name, email=email, message=message_text)

	if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in content_type:
		return JsonResponse({'status': 'ok', 'message': "Thank you for your message. I'll get back to you soon."})

	messages.success(request, "Thank you for your message! I'll get back to you soon.")
	return redirect(request.META.get('HTTP_REFERER', '/') + '#contact')

