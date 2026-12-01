from django.contrib import admin
from .models import Profile, Project, Skill, Contact


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    pass


admin.site.register(Project)
admin.site.register(Skill)
admin.site.register(Contact)