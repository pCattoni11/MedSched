class DomainError(Exception):
    """Base domain error."""
    pass


class AuthorizationError(DomainError):
    pass


class ValidationError(DomainError):
    pass


class SchedulingError(DomainError):
    pass
