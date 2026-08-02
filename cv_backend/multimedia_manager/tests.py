from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase

from .utils import validate_image_file, validate_document_file


def make_upload(name, size):
    return SimpleUploadedFile(name, b"x" * size)


class ImageValidatorTests(SimpleTestCase):
    def test_accepts_allowed_extension(self):
        validate_image_file(make_upload("photo.png", 1024))
        validate_image_file(make_upload("photo.JPG", 1024))
        validate_image_file(make_upload("photo.jpeg", 1024))
        validate_image_file(make_upload("photo.gif", 1024))

    def test_rejects_unsupported_extension(self):
        with self.assertRaises(ValidationError):
            validate_image_file(make_upload("photo.svg", 1024))
        with self.assertRaises(ValidationError):
            validate_image_file(make_upload("malware.exe", 1024))
        with self.assertRaises(ValidationError):
            validate_image_file(make_upload("noext", 1024))

    def test_rejects_image_over_size_limit(self):
        oversized = make_upload("photo.png", (5 * 1024 * 1024) + 1)
        with self.assertRaises(ValidationError):
            validate_image_file(oversized)

    def test_accepts_image_under_size_limit(self):
        validate_image_file(make_upload("photo.png", 5 * 1024 * 1024))


class DocumentValidatorTests(SimpleTestCase):
    def test_accepts_pdf(self):
        validate_document_file(make_upload("cv.pdf", 1024))
        validate_document_file(make_upload("CV.PDF", 1024))

    def test_rejects_non_pdf(self):
        with self.assertRaises(ValidationError):
            validate_document_file(make_upload("cv.txt", 1024))
        with self.assertRaises(ValidationError):
            validate_document_file(make_upload("cv.docx", 1024))
        with self.assertRaises(ValidationError):
            validate_document_file(make_upload("script.sh", 1024))

    def test_rejects_document_over_size_limit(self):
        oversized = make_upload("cv.pdf", (10 * 1024 * 1024) + 1)
        with self.assertRaises(ValidationError):
            validate_document_file(oversized)

    def test_accepts_document_under_size_limit(self):
        validate_document_file(make_upload("cv.pdf", 10 * 1024 * 1024))
