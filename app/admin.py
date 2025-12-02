from django.contrib import admin
from . import models


@admin.register(models.Skill)
class SkillAdmin(admin.ModelAdmin):
	list_display = ('name', 'category', 'proficiency')
	search_fields = ('name',)
	list_filter = ('category',)
	prepopulated_fields = {'slug': ('name',)}


@admin.register(models.Project)
class ProjectAdmin(admin.ModelAdmin):
	list_display = ('title', 'featured', 'order', 'created_at')
	search_fields = ('title', 'short_description', 'description')
	list_filter = ('featured',)
	prepopulated_fields = {'slug': ('title',)}
	filter_horizontal = ('tech_stack',)
	ordering = ('order', '-created_at')


@admin.register(models.Experience)
class ExperienceAdmin(admin.ModelAdmin):
	list_display = ('title', 'company', 'start_date', 'end_date', 'is_current')
	search_fields = ('title', 'company', 'description')
	list_filter = ('is_current',)
	ordering = ('order', '-start_date')


@admin.register(models.Education)
class EducationAdmin(admin.ModelAdmin):
	list_display = ('degree', 'institution', 'start_date', 'end_date')
	search_fields = ('institution', 'degree')
	ordering = ('order', '-start_date')


@admin.register(models.ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
	list_display = ('name', 'email', 'created_at', 'is_read')
	search_fields = ('name', 'email', 'message')
	list_filter = ('is_read',)
	readonly_fields = ('name', 'email', 'message', 'created_at')
