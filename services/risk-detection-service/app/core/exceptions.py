class RiskServiceError(Exception):
    status_code: int = 400
    detail: str = "Risk service error"

    def __init__(self, detail: str | None = None):
        self.detail = detail or self.detail
        super().__init__(self.detail)


class NotFoundError(RiskServiceError):
    status_code = 404
    detail = "Resource not found"


class ValidationError(RiskServiceError):
    status_code = 422
    detail = "Validation error"


class ConflictError(RiskServiceError):
    status_code = 409
    detail = "Conflict error"


class PersistenceError(RiskServiceError):
    status_code = 500
    detail = "Persistence error"


class BusinessRuleError(RiskServiceError):
    status_code = 400
    detail = "Business rule violation"
