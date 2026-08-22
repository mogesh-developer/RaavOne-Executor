import pytest

from raavone_executor.execution import RetryPolicy


def test_default_retry_policy():
    policy = RetryPolicy()

    assert policy.max_attempts == 1
    assert policy.delay_seconds == 0.0


def test_retry_policy_allows_retries():
    policy = RetryPolicy(max_attempts=3)

    assert policy.should_retry(1) is True
    assert policy.should_retry(2) is True
    assert policy.should_retry(3) is False


def test_retry_policy_rejects_invalid_attempts():
    with pytest.raises(ValueError):
        RetryPolicy(max_attempts=0)


def test_retry_policy_rejects_negative_delay():
    with pytest.raises(ValueError):
        RetryPolicy(delay_seconds=-1)