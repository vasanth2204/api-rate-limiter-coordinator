import time

from request_sentinal.algorithms.token_bucket import TokenBucket

def test_token_bucket_consumption():
    bucket = TokenBucket(capacity=10, refill_rate=1)

    assert bucket.consume(5) is True
    assert bucket.consume(6) is False

def test_token_bucket_refill():
    bucket = TokenBucket(capacity=10, refill_rate=1)

    assert bucket.consume(10) is True
    time.sleep(1.1)
    assert bucket.consume(1) is True
