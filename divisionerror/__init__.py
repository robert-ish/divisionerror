import builtins
class DivisionError(BaseException):
    """Raised when you use division."""
    pass
class FloorDivisionError(DivisionError):
    """Raised when you use floor division"""
    pass
class CursedInt(int):
    """Integer, but raises an error when using division."""
    def __truediv__(self, other):
        raise DivisionError('You divided. Thats the error.')
    def __floordiv__(self, other):
        raise FloorDivisionError("Don't even try.")
class CursedFloat(int):
    """Float, but raises an error when using division."""
    def __truediv__(self, other):
        raise DivisionError('You divided. Thats the error.')
    def __floordiv__(self, other):
        raise FloorDivisionError("Don't even try.")

builtins.int = CursedInt
builtins.float = CursedFloat
