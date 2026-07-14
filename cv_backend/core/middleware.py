from django.conf import settings
from django.utils import translation


class SupportedLanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.supported_languages = {code for code, _name in settings.LANGUAGES}

    def __call__(self, request):
        language = self.get_language(request)
        if language in self.supported_languages:
            translation.activate(language)
            request.LANGUAGE_CODE = language
        return self.get_response(request)

    def get_language(self, request):
        query_language = request.GET.get('lang')
        if query_language:
            return query_language.split('-')[0].lower()

        accept_language = request.headers.get('Accept-Language', '')
        for language_range in accept_language.split(','):
            language = language_range.split(';')[0].strip().split('-')[0].lower()
            if language:
                return language
        return None
