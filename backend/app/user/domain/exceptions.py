from core.exceptions import BaseDomainException

class NotFoundUserException(BaseDomainException):
    pass

class NotFoundRefreshTokenException(BaseDomainException):
    pass

class InvalidRefreshTokenException(BaseDomainException):
    pass

class UserAlreadyExistsException(BaseDomainException):
    pass

class LoginInvalidFieldException(BaseDomainException):
    pass