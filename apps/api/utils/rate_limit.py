"""Rate limiting utilities."""

import time
from typing import Dict, Optional


class TokenBucket:
    """Token bucket rate limiter."""
    
    def __init__(self, capacity: int, refill_rate: float):
        """Initialize token bucket.
        
        Args:
            capacity: Maximum number of tokens
            refill_rate: Tokens added per second
        """
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill = time.time()
    
    def consume(self, tokens: int = 1) -> bool:
        """Try to consume tokens from the bucket.
        
        Args:
            tokens: Number of tokens to consume
            
        Returns:
            True if tokens were consumed, False if rate limited
        """
        self._refill()
        
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False
    
    def _refill(self) -> None:
        """Refill tokens based on elapsed time."""
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)
        self.last_refill = now
    
    def time_until_refill(self) -> float:
        """Get time until bucket has tokens available."""
        if self.tokens >= 1:
            return 0.0
        
        tokens_needed = 1 - self.tokens
        return tokens_needed / self.refill_rate


class RateLimiter:
    """Rate limiter for multiple clients."""
    
    def __init__(self, requests_per_minute: int):
        """Initialize rate limiter.
        
        Args:
            requests_per_minute: Maximum requests per minute
        """
        self.requests_per_minute = requests_per_minute
        self.buckets: Dict[str, TokenBucket] = {}
        self.cleanup_interval = 300  # Clean up old buckets every 5 minutes
        self.last_cleanup = time.time()
    
    def is_allowed(self, key: str) -> tuple[bool, Optional[float]]:
        """Check if request is allowed for the given key.
        
        Args:
            key: Unique identifier (IP, user ID, etc.)
            
        Returns:
            Tuple of (is_allowed, retry_after_seconds)
        """
        self._cleanup_old_buckets()
        
        if key not in self.buckets:
            self.buckets[key] = TokenBucket(
                capacity=self.requests_per_minute,
                refill_rate=self.requests_per_minute / 60.0
            )
        
        bucket = self.buckets[key]
        
        if bucket.consume():
            return True, None
        else:
            retry_after = bucket.time_until_refill()
            return False, retry_after
    
    def _cleanup_old_buckets(self) -> None:
        """Remove old, empty buckets."""
        now = time.time()
        if now - self.last_cleanup < self.cleanup_interval:
            return
        
        keys_to_remove = []
        for key, bucket in self.buckets.items():
            if bucket.tokens >= bucket.capacity and now - bucket.last_refill > 300:
                keys_to_remove.append(key)
        
        for key in keys_to_remove:
            del self.buckets[key]
        
        self.last_cleanup = now


# Global rate limiter instance
rate_limiter = RateLimiter(120)  # Default 120 requests per minute
