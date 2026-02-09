# API Design Style Guide

## RESTful Naming Conventions

### Resource Naming
- Use plural nouns for collection resources: `/orders`, `/customers`, `/products`
- Use kebab-case for multi-word resources: `/line-items`, `/shipping-addresses`
- Nest resources to express relationships: `/customers/{id}/orders`
- Limit nesting to two levels maximum: avoid `/customers/{id}/orders/{id}/items/{id}`
- Use query parameters for filtering, not path segments: `/orders?status=pending`

### HTTP Methods
| Method | Purpose | Idempotent | Request Body |
|--------|---------|------------|--------------|
| GET    | Retrieve resource(s) | Yes | No |
| POST   | Create a resource | No | Yes |
| PUT    | Full replacement of a resource | Yes | Yes |
| PATCH  | Partial update of a resource | No | Yes (JSON Patch or Merge Patch) |
| DELETE | Remove a resource | Yes | No |

### URL Structure
```
https://api.example.com/v1/orders?status=pending&sort=-created_at&page=2&per_page=25
```

## Versioning Strategies

### URL Path Versioning (Recommended)
```
GET /v1/orders
GET /v2/orders
```
- Simple, explicit, easy to route
- Enables running multiple versions simultaneously
- Clear in logs and monitoring

### Header Versioning (Alternative)
```
Accept: application/vnd.example.v2+json
```
- Cleaner URLs
- More complex client implementation
- Harder to test in browser

### Version Lifecycle
- Support at most two major versions concurrently (N and N-1)
- Announce deprecation at least 6 months before sunsetting
- Return `Sunset` and `Deprecation` headers on deprecated versions

## Error Response Format (RFC 7807)

All error responses should follow the Problem Details format:

```json
{
  "type": "https://api.example.com/problems/insufficient-funds",
  "title": "Insufficient Funds",
  "status": 422,
  "detail": "Account balance of $10.00 is insufficient for the requested transfer of $25.00.",
  "instance": "/transfers/abc-123",
  "balance": 10.00,
  "required": 25.00
}
```

### Standard HTTP Status Codes
- `400` - Bad Request (validation errors, malformed input)
- `401` - Unauthorized (missing or invalid authentication)
- `403` - Forbidden (authenticated but not authorized)
- `404` - Not Found (resource does not exist)
- `409` - Conflict (state conflict, duplicate resource)
- `422` - Unprocessable Entity (semantic validation failure)
- `429` - Too Many Requests (rate limit exceeded)
- `500` - Internal Server Error (unexpected server failure)

## Pagination Patterns

### Offset-Based (Simple, Suitable for Most Cases)
```
GET /orders?page=3&per_page=25
```
Response includes:
```json
{
  "data": [...],
  "pagination": {
    "page": 3,
    "per_page": 25,
    "total_items": 342,
    "total_pages": 14
  }
}
```

### Cursor-Based (Recommended for Large or Real-Time Datasets)
```
GET /orders?after=eyJpZCI6MTAwfQ&limit=25
```
Response includes:
```json
{
  "data": [...],
  "pagination": {
    "has_next_page": true,
    "next_cursor": "eyJpZCI6MTI1fQ",
    "has_previous_page": true,
    "previous_cursor": "eyJpZCI6MTAxfQ"
  }
}
```

## Authentication Approaches

### Bearer Token (JWT or Opaque)
```
Authorization: Bearer eyJhbGciOiJSUzI1NiIs...
```
- Use short-lived access tokens (15 minutes) with refresh tokens
- Validate tokens on every request; do not trust client-side expiry
- Include minimal claims in JWTs (sub, roles, exp)

### API Keys (Machine-to-Machine)
```
X-API-Key: sk_live_abc123def456
```
- Use for server-to-server communication only
- Prefix keys to identify type: `sk_live_`, `sk_test_`
- Support key rotation without downtime (accept old key during grace period)

## Rate Limiting Headers

Include these headers on every response:
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 847
X-RateLimit-Reset: 1640995200
Retry-After: 30
```

- `X-RateLimit-Limit` - Maximum requests allowed in the window
- `X-RateLimit-Remaining` - Requests remaining in current window
- `X-RateLimit-Reset` - Unix timestamp when the window resets
- `Retry-After` - Seconds to wait (only on 429 responses)

## Documentation Standards (OpenAPI)

### Requirements
- Every API must have an OpenAPI 3.1 specification as source of truth
- Specifications must be version-controlled alongside code
- Generate documentation from the spec (Redoc, Stoplight, SwaggerUI)
- Include example request/response bodies for every operation
- Document all error responses with Problem Details examples
- Use `$ref` to share common schemas and avoid duplication
- Tag operations by resource for logical grouping
- Include `description` on every operation, parameter, and schema property
