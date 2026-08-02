from django.core.exceptions import ValidationError

MAX_IMAGE_SIZE_MB = 5
MAX_DOCUMENT_SIZE_MB = 10


def validate_image_file(file):
    """Ensure that only allowed image file formats and sizes are accepted."""
    allowed_extensions = ['jpg', 'jpeg', 'png', 'gif']
    file_extension = file.name.split('.')[-1].lower()
    if file_extension not in allowed_extensions:
        raise ValidationError(f"Unsupported file extension '{file_extension}'. Allowed extensions: {', '.join(allowed_extensions)}")

    if file.size and file.size > MAX_IMAGE_SIZE_MB * 1024 * 1024:
        raise ValidationError(f"Image too large. Maximum allowed size is {MAX_IMAGE_SIZE_MB} MB.")


def validate_document_file(file):
    """Ensure that only PDF documents are accepted."""
    file_extension = file.name.split('.')[-1].lower()
    if file_extension != 'pdf':
        raise ValidationError("Unsupported file type. Only PDF documents are allowed.")

    if file.size and file.size > MAX_DOCUMENT_SIZE_MB * 1024 * 1024:
        raise ValidationError(f"Document too large. Maximum allowed size is {MAX_DOCUMENT_SIZE_MB} MB.")
