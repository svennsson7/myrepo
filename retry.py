import time
import logging
from functools import wraps

logger = logging.getLogger(__name__)


def retry(max_attempts=3, delay=1.0, backoff=2.0, exceptions=(Exception,)):
    """
    Decorator that retries a function on failure with exponential backoff.

    Args:
        max_attempts: Maximum number of attempts (default: 3)
        delay: Initial delay between retries in seconds (default: 1.0)
        backoff: Multiplier applied to delay after each retry (default: 2.0)
        exceptions: Tuple of exception types to retry on (default: all exceptions)
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 1
            current_delay = delay
            while attempt <= max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == max_attempts:
                        logger.error(
                            "Function '%s' failed after %d attempts: %s",
                            func.__name__, max_attempts, e
                        )
                        raise
                    logger.warning(
                        "Function '%s' attempt %d/%d failed: %s. Retrying in %.1fs...",
                        func.__name__, attempt, max_attempts, e, current_delay
                    )
                    time.sleep(current_delay)
                    current_delay *= backoff
                    attempt += 1
        return wrapper
    return decorator


def retry_call(func, args=(), kwargs=None, max_attempts=3, delay=1.0, backoff=2.0, exceptions=(Exception,)):
    """
    Call a function with retry logic (non-decorator form).

    Args:
        func: The function to call
        args: Positional arguments to pass to the function
        kwargs: Keyword arguments to pass to the function
        max_attempts: Maximum number of attempts (default: 3)
        delay: Initial delay between retries in seconds (default: 1.0)
        backoff: Multiplier applied to delay after each retry (default: 2.0)
        exceptions: Tuple of exception types to retry on (default: all exceptions)

    Returns:
        The return value of the function on success.

    Raises:
        The last exception raised by the function after all attempts are exhausted.
    """
    if kwargs is None:
        kwargs = {}

    attempt = 1
    current_delay = delay
    while attempt <= max_attempts:
        try:
            return func(*args, **kwargs)
        except exceptions as e:
            if attempt == max_attempts:
                logger.error(
                    "Function '%s' failed after %d attempts: %s",
                    getattr(func, "__name__", repr(func)), max_attempts, e
                )
                raise
            logger.warning(
                "Function '%s' attempt %d/%d failed: %s. Retrying in %.1fs...",
                getattr(func, "__name__", repr(func)), attempt, max_attempts, e, current_delay
            )
            time.sleep(current_delay)
            current_delay *= backoff
            attempt += 1
