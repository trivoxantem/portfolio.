from django.db import models
from django.utils.text import slugify


# Portfolio models: Project, Skill, Experience, Education, ContactMessage


class Skill(models.Model):
	BACKEND = 'backend'
	FRONTEND = 'frontend'
	DEVOPS = 'devops'
	OTHER = 'other'

	CATEGORY_CHOICES = [
		(BACKEND, 'Backend'),
		(FRONTEND, 'Frontend'),
		(DEVOPS, 'DevOps / Tools'),
		(OTHER, 'Other'),
	]

	name = models.CharField(max_length=100, unique=True)
	slug = models.SlugField(max_length=120, unique=True, blank=True)
	category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default=OTHER)
	proficiency = models.PositiveSmallIntegerField(null=True, blank=True, help_text='0-100')

	class Meta:
		ordering = ['name']

	def __str__(self):
		return self.name

	def save(self, *args, **kwargs):
		if not self.slug:
			self.slug = slugify(self.name)
		super().save(*args, **kwargs)


class Project(models.Model):
	title = models.CharField(max_length=200)
	slug = models.SlugField(max_length=220, unique=True, blank=True)
	short_description = models.CharField(max_length=255, blank=True)
	description = models.TextField(blank=True)
	image_url = models.URLField(blank=True, help_text='Optional image URL or illustration')
	repo_url = models.URLField(blank=True)
	demo_url = models.URLField(blank=True)
	tech_stack = models.ManyToManyField(Skill, blank=True, related_name='projects')
	featured = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	order = models.PositiveIntegerField(default=0, help_text='Lower numbers appear first')

	class Meta:
		ordering = ['order', '-created_at']

	def __str__(self):
		return self.title

	def save(self, *args, **kwargs):
		if not self.slug:
			base = slugify(self.title)[:200]
			slug = base
			# avoid slug collisions
			idx = 1
			while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
				slug = f"{base}-{idx}"
				idx += 1
			self.slug = slug
		super().save(*args, **kwargs)


class Experience(models.Model):
	title = models.CharField(max_length=200)
	company = models.CharField(max_length=200)
	location = models.CharField(max_length=200, blank=True)
	start_date = models.DateField(null=True, blank=True)
	end_date = models.DateField(null=True, blank=True)
	is_current = models.BooleanField(default=False)
	description = models.TextField(blank=True)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ['order', '-start_date']

	def __str__(self):
		return f"{self.title} @ {self.company}"


class Education(models.Model):
	institution = models.CharField(max_length=250)
	degree = models.CharField(max_length=250, blank=True)
	field_of_study = models.CharField(max_length=200, blank=True)
	start_date = models.DateField(null=True, blank=True)
	end_date = models.DateField(null=True, blank=True)
	description = models.TextField(blank=True)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ['order', '-start_date']

	def __str__(self):
		return f"{self.degree or 'Study'} — {self.institution}"


class ContactMessage(models.Model):
	name = models.CharField(max_length=200)
	email = models.EmailField()
	message = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)
	is_read = models.BooleanField(default=False)

	class Meta:
		ordering = ['-created_at']

	def __str__(self):
		return f"Message from {self.name} <{self.email}>"

