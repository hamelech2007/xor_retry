import functools
from typing import TypeVar, Callable, Any, Optional


R = TypeVar("R")


def retry(func: Callable[..., R]) -> Callable[..., R]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> R:
        result: Optional[R] = None
        while result is None:
            result = func(*args, **kwargs)
        return result
    return wrapper
