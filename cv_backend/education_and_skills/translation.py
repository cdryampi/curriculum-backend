from modeltranslation.translator import TranslationOptions, register

from .models import Course, Education, Skill


@register(Education)
class EducationTranslationOptions(TranslationOptions):
    fields = ('title', 'subtitle', 'institution', 'description')


@register(Skill)
class SkillTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('title', 'description')
