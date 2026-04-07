from fastapi import status


class AppException(Exception):
    def __init__(self, message: str, status_code: int = status.HTTP_400_BAD_REQUEST, code: str | None = None):
        self.message = message
        self.status_code = status_code
        self.code = code
        super().__init__(message)


class NotFoundException(AppException):
    def __init__(self, message: str = 'Resource not found', code: str = 'resource_not_found'):
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND, code=code)


class ConflictException(AppException):
    def __init__(self, message: str = 'Resource conflict', code: str = 'resource_conflict'):
        super().__init__(message=message, status_code=status.HTTP_409_CONFLICT, code=code)


class BadRequestException(AppException):
    def __init__(self, message: str = 'Bad request', code: str = 'bad_request'):
        super().__init__(message=message, status_code=status.HTTP_400_BAD_REQUEST, code=code)


class ServiceUnavailableException(AppException):
    def __init__(self, message: str = 'Service unavailable', code: str = 'service_unavailable'):
        super().__init__(message=message, status_code=status.HTTP_503_SERVICE_UNAVAILABLE, code=code)
