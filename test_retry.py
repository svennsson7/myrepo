import pytest
from unittest.mock import MagicMock, patch
from retry import retry, retry_call


class TestRetryDecorator:
    def test_succeeds_on_first_attempt(self):
        mock = MagicMock(return_value="ok")

        @retry(max_attempts=3)
        def func():
            return mock()

        assert func() == "ok"
        assert mock.call_count == 1

    def test_retries_on_failure_and_succeeds(self):
        mock = MagicMock(side_effect=[ValueError("fail"), ValueError("fail"), "ok"])

        @retry(max_attempts=3, delay=0)
        def func():
            return mock()

        assert func() == "ok"
        assert mock.call_count == 3

    def test_raises_after_max_attempts(self):
        mock = MagicMock(side_effect=ValueError("always fails"))

        @retry(max_attempts=3, delay=0)
        def func():
            return mock()

        with pytest.raises(ValueError, match="always fails"):
            func()
        assert mock.call_count == 3

    def test_only_retries_specified_exceptions(self):
        mock = MagicMock(side_effect=TypeError("wrong type"))

        @retry(max_attempts=3, delay=0, exceptions=(ValueError,))
        def func():
            return mock()

        with pytest.raises(TypeError):
            func()
        assert mock.call_count == 1

    def test_exponential_backoff(self):
        mock = MagicMock(side_effect=[Exception("fail"), Exception("fail"), "ok"])
        sleep_calls = []

        with patch("retry.time.sleep", side_effect=lambda s: sleep_calls.append(s)):
            @retry(max_attempts=3, delay=1.0, backoff=2.0)
            def func():
                return mock()

            func()

        assert sleep_calls == [1.0, 2.0]

    def test_preserves_function_name(self):
        @retry()
        def my_function():
            pass

        assert my_function.__name__ == "my_function"


class TestRetryCall:
    def test_succeeds_on_first_attempt(self):
        mock = MagicMock(return_value=42)
        assert retry_call(mock, max_attempts=3) == 42
        assert mock.call_count == 1

    def test_retries_and_succeeds(self):
        mock = MagicMock(side_effect=[RuntimeError("err"), "success"])
        result = retry_call(mock, max_attempts=2, delay=0)
        assert result == "success"
        assert mock.call_count == 2

    def test_raises_after_max_attempts(self):
        mock = MagicMock(side_effect=RuntimeError("always"))
        with pytest.raises(RuntimeError, match="always"):
            retry_call(mock, max_attempts=2, delay=0)
        assert mock.call_count == 2

    def test_passes_args_and_kwargs(self):
        mock = MagicMock(return_value="result")
        retry_call(mock, args=(1, 2), kwargs={"key": "val"}, max_attempts=1)
        mock.assert_called_once_with(1, 2, key="val")
