from unittest.mock import patch

from request_sentinal.algorithms.token_bucket import TokenBucket


def test_consume_available_tokens():
    bucket = TokenBucket(capacity=10, refill_rate=1)

    assert bucket.consume(5) is True


def test_reject_when_tokens_are_insufficient():
    bucket = TokenBucket(capacity=10, refill_rate=1)

    assert bucket.consume(8) is True
    assert bucket.consume(5) is False


def test_tokens_refill_over_time():
    bucket = TokenBucket(capacity=10, refill_rate=1)

    with patch("request_sentinal.algorithms.token_bucket.time.time") as mock_time:
        mock_time.return_value = 100.0
        assert bucket.consume(10) is True

        mock_time.return_value = 106.0
        assert bucket.consume(6) is True


def test_bucket_does_not_exceed_capacity():
    bucket = TokenBucket(capacity=10, refill_rate=5)

    with patch("request_sentinal.algorithms.token_bucket.time.time") as mock_time:
        mock_time.return_value = 100.0
        assert bucket.consume(10) is True

        mock_time.return_value = 110.0
        assert bucket.consume(10) is True

        assert bucket.consume(1) is False


def test_consume_zero_tokens():
    bucket = TokenBucket(capacity=10, refill_rate=1)

    assert bucket.consume(0) is True
