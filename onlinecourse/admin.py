from django.contrib import admin

from .models import (
    Course,
    Lesson,
    Instructor,
    Learner,
    Question,
    Choice,
    Submission
)

# Inline Choice
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2


# Inline Question
class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


# Question Admin
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]


# Course Admin
class CourseAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]


# Register models
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson)
admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)