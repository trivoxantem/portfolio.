from django.test import TestCase
from .models import Skill, Project, ContactMessage


class ModelsSmokeTest(TestCase):
	def test_skill_and_slug_auto_created(self):
		skill = Skill.objects.create(name='Django', category=Skill.BACKEND, proficiency=90)
		self.assertEqual(str(skill), 'Django')
		self.assertTrue(skill.slug)

	def test_project_creation_and_slug_uniqueness(self):
		p1 = Project.objects.create(title='My Cool App', short_description='x')
		p2 = Project.objects.create(title='My Cool App', short_description='y')
		self.assertNotEqual(p1.slug, p2.slug)

	def test_contact_message_saved(self):
		msg = ContactMessage.objects.create(name='Alice', email='alice@example.com', message='Hello')
		self.assertIn('Alice', str(msg))
