# CORS Configuration Guide

## Overview

This project uses **FastAPI's built-in CORSMiddleware**, which is the best and recommended middleware solution for FastAPI applications. It provides:

- ✅ **Built-in and well-maintained** by the FastAPI team
- ✅ **Efficient and lightweight**
- ✅ **Full CORS specification support**
- ✅ **Easy to configure** via environment variables
- ✅ **Production-ready** with proper security defaults

## Current Configuration

CORS is configured in `app/config.py` and applied in `app/main.py`.

### Default Settings (Development)

```python
cors_origins: ["http://localhost:3000", "http://localhost:3001"]
cors_allow_credentials: True
cors_allow_methods: ["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"]
cors_allow_headers: ["*"]
cors_max_age: 600  # 10 minutes
```

## Configuration via Environment Variables

### 1. Create a `.env` file

Copy the example file and customize it:

```bash
cp env.example .env
```

### 2. Configure CORS Origins

**Development:**

```env
CORS_ORIGINS=http://localhost:3000,http://localhost:3001,http://127.0.0.1:3000
```

**Production:**

```env
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

### 3. Other CORS Settings

```env
# Allow cookies and authentication headers
CORS_ALLOW_CREDENTIALS=True

# Allowed HTTP methods (comma-separated)
CORS_ALLOW_METHODS=GET,POST,PUT,DELETE,OPTIONS,PATCH

# Allowed headers (* for all, or specify: Content-Type,Authorization)
CORS_ALLOW_HEADERS=*

# Cache preflight requests (seconds)
CORS_MAX_AGE=600
```

## Security Best Practices

### ✅ DO:

1. **Specify exact origins in production**

   ```env
   CORS_ORIGINS=https://yourdomain.com
   ```

2. **Use HTTPS in production**

   ```env
   CORS_ORIGINS=https://yourdomain.com
   ```

3. **Limit allowed methods**

   ```env
   CORS_ALLOW_METHODS=GET,POST,PUT,DELETE
   ```

4. **Specify exact headers when possible**
   ```env
   CORS_ALLOW_HEADERS=Content-Type,Authorization
   ```

### ❌ DON'T:

1. **Never use `*` for origins in production**

   ```env
   # BAD - Don't do this in production!
   CORS_ORIGINS=*
   ```

2. **Don't allow credentials with wildcard origins**

   ```python
   # BAD - Security risk!
   allow_origins=["*"]
   allow_credentials=True
   ```

3. **Don't expose sensitive headers**
   - Be careful with custom headers containing sensitive data

## Testing CORS

### Using curl

```bash
# Test preflight request
curl -X OPTIONS http://localhost:8000/users/ \
  -H "Origin: http://localhost:3000" \
  -H "Access-Control-Request-Method: POST" \
  -v

# Test actual request
curl -X GET http://localhost:8000/users/ \
  -H "Origin: http://localhost:3000" \
  -v
```

### Using JavaScript (Frontend)

```javascript
// Fetch API
fetch('http://localhost:8000/users/', {
  method: 'GET',
  headers: {
    'Content-Type': 'application/json',
  },
  credentials: 'include', // Include cookies
})
  .then((response) => response.json())
  .then((data) => console.log(data));

// Axios
axios
  .get('http://localhost:8000/users/', {
    withCredentials: true, // Include cookies
  })
  .then((response) => console.log(response.data));
```

## Common CORS Headers

| Header                             | Description              |
| ---------------------------------- | ------------------------ |
| `Access-Control-Allow-Origin`      | Allowed origins          |
| `Access-Control-Allow-Methods`     | Allowed HTTP methods     |
| `Access-Control-Allow-Headers`     | Allowed request headers  |
| `Access-Control-Allow-Credentials` | Allow cookies/auth       |
| `Access-Control-Max-Age`           | Cache preflight duration |

## Troubleshooting

### Error: "No 'Access-Control-Allow-Origin' header"

**Solution:** Add your frontend URL to `CORS_ORIGINS`

```env
CORS_ORIGINS=http://localhost:3000
```

### Error: "Credentials not supported if origin is '\*'"

**Solution:** Specify exact origins instead of wildcard

```env
# BAD
CORS_ORIGINS=*

# GOOD
CORS_ORIGINS=http://localhost:3000
```

### Error: "Method not allowed"

**Solution:** Add the method to `CORS_ALLOW_METHODS`

```env
CORS_ALLOW_METHODS=GET,POST,PUT,DELETE,OPTIONS,PATCH
```

## Why CORSMiddleware?

### Alternatives Considered:

1. **fastapi-cors** - Redundant, FastAPI has built-in CORS
2. **flask-cors** - For Flask, not FastAPI
3. **django-cors-headers** - For Django, not FastAPI
4. **Custom middleware** - Unnecessary complexity

### Why Built-in CORSMiddleware Wins:

- ✅ Native FastAPI integration
- ✅ Maintained by FastAPI core team
- ✅ Zero additional dependencies
- ✅ Optimal performance
- ✅ Full CORS spec compliance
- ✅ Well-documented
- ✅ Production-tested

## Production Deployment Checklist

- [ ] Set specific `CORS_ORIGINS` (no wildcards)
- [ ] Use HTTPS origins only
- [ ] Limit `CORS_ALLOW_METHODS` to required methods
- [ ] Specify exact `CORS_ALLOW_HEADERS` if possible
- [ ] Set appropriate `CORS_MAX_AGE`
- [ ] Test with your frontend
- [ ] Monitor CORS errors in production
- [ ] Set `DEBUG=False`

## Resources

- [FastAPI CORS Documentation](https://fastapi.tiangolo.com/tutorial/cors/)
- [MDN CORS Documentation](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)
- [OWASP CORS Security](https://owasp.org/www-community/attacks/CORS_OriginHeaderScrutiny)
