# Middleware Architecture

## Overview

This project uses a carefully selected set of middleware components to ensure security, performance, and proper API functionality.

## Current Middleware Stack

### 1. **CORSMiddleware** (FastAPI Built-in) ✅

**Purpose:** Handle Cross-Origin Resource Sharing (CORS) for browser-based clients

**Location:** `app/main.py`

**Configuration:** `app/config.py`

**Why This One:**

- Native FastAPI integration
- Maintained by FastAPI core team
- Zero additional dependencies
- Full CORS specification compliance
- Production-tested and battle-hardened

**Features:**

- ✅ Configurable allowed origins
- ✅ Credential support (cookies, auth headers)
- ✅ Method filtering (GET, POST, PUT, DELETE, etc.)
- ✅ Header filtering
- ✅ Preflight request caching
- ✅ Environment variable configuration

**Security:**

- Prevents unauthorized cross-origin requests
- Configurable per environment (dev/prod)
- No wildcard origins in production
- Proper credential handling

## Middleware Order

FastAPI processes middleware in the order they are added. Current order:

```python
1. CORSMiddleware (first)
   ↓
2. API Routes
```

**Why this order?**

- CORS must be first to handle preflight OPTIONS requests
- Allows browsers to verify permissions before actual requests

## Future Middleware Considerations

### Authentication Middleware (When Needed)

When implementing authentication:

```python
from fastapi.security import HTTPBearer

# Add after CORS
app.add_middleware(
    AuthenticationMiddleware,
    backend=JWTAuthBackend()
)
```

### Rate Limiting (For Production)

Consider adding rate limiting:

```python
# slowapi or fastapi-limiter
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
```

### Compression (For Performance)

For large JSON responses:

```python
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZIPMiddleware, minimum_size=1000)
```

### Logging/Monitoring

Request/response logging:

```python
from starlette.middleware.base import BaseHTTPMiddleware

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        # Log request
        response = await call_next(request)
        # Log response
        return response
```

## Middleware Best Practices

### ✅ DO:

1. **Keep middleware minimal** - Only add what you need
2. **Order matters** - CORS first, auth second, logging last
3. **Configure via environment** - Use settings for all config
4. **Test middleware** - Verify CORS, auth, rate limits work
5. **Document changes** - Keep this file updated

### ❌ DON'T:

1. **Don't add unnecessary middleware** - Each adds latency
2. **Don't use deprecated packages** - Stick to FastAPI built-ins
3. **Don't hardcode config** - Use environment variables
4. **Don't skip security middleware** - CORS, auth are critical
5. **Don't forget error handling** - Middleware should handle exceptions

## Performance Impact

| Middleware    | Impact         | Notes                     |
| ------------- | -------------- | ------------------------- |
| CORS          | Minimal (~1ms) | Only adds headers         |
| GZip          | Variable       | Depends on response size  |
| Auth          | Low (~2-5ms)   | JWT validation            |
| Rate Limiting | Low (~1-2ms)   | Memory/Redis lookup       |
| Logging       | Low (~1-3ms)   | Async logging recommended |

## Testing Middleware

### CORS Testing

```bash
# Test preflight
curl -X OPTIONS http://localhost:8000/users/ \
  -H "Origin: http://localhost:3000" \
  -H "Access-Control-Request-Method: POST" \
  -v

# Verify headers in response:
# - Access-Control-Allow-Origin
# - Access-Control-Allow-Methods
# - Access-Control-Allow-Headers
```

### Load Testing

```bash
# Install Apache Bench
apt-get install apache2-utils

# Test performance
ab -n 1000 -c 10 http://localhost:8000/health
```

## Monitoring Middleware Health

### Key Metrics

1. **Response Time** - Track middleware overhead
2. **Error Rate** - CORS rejections, auth failures
3. **Request Count** - Rate limit hits
4. **Cache Hit Rate** - CORS preflight cache efficiency

### Logging

All middleware events are logged via Python's `logging` module:

```python
import logging
logger = logging.getLogger(__name__)
```

## Resources

- [FastAPI Middleware Docs](https://fastapi.tiangolo.com/advanced/middleware/)
- [Starlette Middleware](https://www.starlette.io/middleware/)
- [ASGI Middleware Spec](https://asgi.readthedocs.io/en/latest/specs/main.html)

## Current Status

✅ **Production Ready**

- CORS properly configured
- Environment variable support
- Security best practices followed
- Documentation complete

## Changelog

| Date       | Change                                 | Version |
| ---------- | -------------------------------------- | ------- |
| 2024-10-09 | Added CORS configuration with env vars | 1.0.0   |
| 2024-10-09 | Improved CORS security settings        | 1.0.0   |
