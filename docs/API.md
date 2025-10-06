# NEXUS API Reference

Complete API documentation for NEXUS backend services. The API is built with FastAPI and provides endpoints for Gmail integration and AI-powered email analysis.

## Base URL

- **Development**: `http://localhost:8000`
- **Production**: Configure via environment variables

## API Versions

NEXUS currently supports two API versions:

- **Legacy API**: `/api/*` (maintained for compatibility)
- **V2 API**: `/api/v1/*` (recommended, service layer architecture)

This documentation covers both versions where applicable.

---

## Authentication

### Gmail OAuth2 Flow

NEXUS uses OAuth2 for Gmail authentication. The authentication flow is handled automatically through the web interface.

#### Get Auth Status

**Endpoint**: `GET /api/v1/gmail/auth/status`

**Description**: Check if user is authenticated with Gmail.

**Response**:
```json
{
  "authenticated": true,
  "email": "user@gmail.com"
}
```

#### Initiate Auth

**Endpoint**: `GET /api/gmail/auth`

**Description**: Redirects to Google OAuth2 consent screen.

**Response**: HTTP 302 redirect to Google

#### OAuth Callback

**Endpoint**: `GET /api/gmail/auth/callback`

**Description**: Handles OAuth2 callback from Google.

**Query Parameters**:
- `code`: Authorization code from Google

---

## Email Endpoints

### List Emails

**Endpoint**: `GET /api/v1/gmail/emails`

**Description**: Retrieve emails from Gmail with optional filtering.

**Query Parameters**:
- `category` (optional): Filter by category (inbox, sent, drafts, starred, trash, spam)
- `max_results` (optional): Maximum number of emails to return (default: 50)

**Response**:
```json
{
  "emails": [
    {
      "id": "18f3a2b4c5d6e7f8",
      "threadId": "18f3a2b4c5d6e7f8",
      "subject": "Meeting Tomorrow",
      "from": "colleague@example.com",
      "from_": "colleague@example.com",
      "to": "you@gmail.com",
      "date": "2025-10-07T14:30:00Z",
      "snippet": "Quick reminder about our meeting tomorrow at 2 PM...",
      "body": "Full email body content...",
      "labels": ["INBOX", "UNREAD"],
      "read": false,
      "starred": false,
      "hasAttachments": false
    }
  ],
  "total": 42
}
```

### Get Single Email

**Endpoint**: `GET /api/v1/gmail/emails/{email_id}`

**Description**: Retrieve a specific email by ID.

**Path Parameters**:
- `email_id`: Gmail message ID

**Response**: Same as single email object in List Emails response.

### Search Emails

**Endpoint**: `GET /api/v1/gmail/emails/search`

**Description**: Search emails using Gmail query syntax or semantic search.

**Query Parameters**:
- `q`: Search query (Gmail syntax: `from:user@example.com subject:meeting`)
- `semantic` (optional): Enable AI-powered semantic search (default: false)

**Response**: Same format as List Emails.

**Example Queries**:
```
# Standard Gmail syntax
?q=from:boss@company.com is:unread

# Semantic search (AI-powered)
?q=emails about project deadlines&semantic=true
```

---

## AI Analysis Endpoints

### Summarize Email

**Endpoint**: `POST /api/v1/ai/summarize`

**Description**: Analyze email and extract summary, sentiment, urgency, and category.

**Request Body**:
```json
{
  "subject": "Q4 Budget Review Meeting",
  "body": "Hi team, we need to review the Q4 budget by Friday..."
}
```

**Response**:
```json
{
  "summary": "Request to review Q4 budget by Friday deadline",
  "sentiment": "neutral",
  "urgency": "high",
  "category": "work",
  "confidence": 0.92
}
```

**Sentiment Values**: `positive`, `negative`, `neutral`

**Urgency Values**: `high`, `medium`, `low`

**Category Values**: `work`, `personal`, `promotional`, `social`, `updates`, `forums`, `spam`

### Generate Reply

**Endpoint**: `POST /api/v1/ai/generate-reply`

**Description**: Generate a contextual reply to an email.

**Request Body**:
```json
{
  "subject": "Meeting Tomorrow",
  "body": "Can you attend the 2 PM meeting tomorrow?",
  "tone": "professional"
}
```

**Tone Options**:
- `professional`: Formal business communication
- `casual`: Friendly, relaxed tone
- `concise`: Brief and to the point
- `enthusiastic`: Warm and engaging

**Response**:
```json
{
  "reply": "Thank you for the invitation. I'll be happy to attend the 2 PM meeting tomorrow. Please let me know if there's anything I should prepare in advance.",
  "tone": "professional"
}
```

### Extract Action Items

**Endpoint**: `POST /api/v1/ai/action-items`

**Description**: Extract actionable tasks from email content.

**Request Body**:
```json
{
  "subject": "Project Update",
  "body": "Please review the proposal by Wednesday and send feedback. Also, schedule a follow-up meeting for next week."
}
```

**Response**:
```json
{
  "action_items": [
    {
      "task": "Review the proposal",
      "deadline": "Wednesday",
      "priority": "high"
    },
    {
      "task": "Send feedback on proposal",
      "deadline": "Wednesday",
      "priority": "high"
    },
    {
      "task": "Schedule follow-up meeting",
      "deadline": "next week",
      "priority": "medium"
    }
  ],
  "count": 3
}
```

### Generate Smart Replies

**Endpoint**: `POST /api/v1/ai/smart-replies`

**Description**: Generate multiple quick reply options (Gmail-style).

**Request Body**:
```json
{
  "subject": "Lunch tomorrow?",
  "body": "Hey, want to grab lunch tomorrow around noon?"
}
```

**Response**:
```json
{
  "replies": [
    "Sounds great! See you at noon.",
    "I'd love to, but I'm busy tomorrow. How about Thursday?",
    "Sure, where did you have in mind?",
    "Thanks for the invite, but I'll have to pass this time."
  ]
}
```

### Detect Intent

**Endpoint**: `POST /api/v1/ai/detect-intent`

**Description**: Classify the primary intent of an email.

**Request Body**:
```json
{
  "subject": "Question about invoice",
  "body": "I noticed a discrepancy in last month's invoice. Could you please review it?"
}
```

**Response**:
```json
{
  "intent": "question",
  "confidence": 0.89,
  "sub_intents": ["request_action", "clarification"]
}
```

**Intent Types**:
- `question`: Asking for information
- `request`: Requesting action or favor
- `information`: Sharing information
- `complaint`: Expressing dissatisfaction
- `gratitude`: Thanking someone
- `scheduling`: Meeting/event coordination
- `follow_up`: Following up on previous communication

### Batch Analysis

**Endpoint**: `POST /api/v1/ai/batch-analyze`

**Description**: Analyze multiple emails in one request (efficient inbox triage).

**Request Body**:
```json
{
  "emails": [
    {
      "id": "email1",
      "subject": "Meeting Request",
      "body": "Can we meet tomorrow?"
    },
    {
      "id": "email2",
      "subject": "Invoice #1234",
      "body": "Attached is your invoice..."
    }
  ]
}
```

**Response**:
```json
{
  "results": [
    {
      "id": "email1",
      "summary": "Meeting request for tomorrow",
      "sentiment": "neutral",
      "urgency": "medium",
      "category": "work"
    },
    {
      "id": "email2",
      "summary": "Invoice delivery",
      "sentiment": "neutral",
      "urgency": "low",
      "category": "work"
    }
  ],
  "processed": 2,
  "failed": 0
}
```

---

## Tag/Label Management

### List Tags

**Endpoint**: `GET /api/v1/gmail/tags`

**Description**: Retrieve all Gmail labels/tags.

**Response**:
```json
{
  "labels": [
    {
      "id": "Label_1234567890",
      "name": "Work",
      "color": {
        "backgroundColor": "#3b82f6"
      }
    },
    {
      "id": "Label_0987654321",
      "name": "Personal",
      "color": {
        "backgroundColor": "#10b981"
      }
    }
  ]
}
```

### Apply Tag

**Endpoint**: `POST /api/v1/gmail/emails/{email_id}/tags`

**Description**: Add a label/tag to an email.

**Path Parameters**:
- `email_id`: Gmail message ID

**Request Body**:
```json
{
  "label_id": "Label_1234567890"
}
```

**Response**:
```json
{
  "success": true,
  "message": "Label applied successfully"
}
```

### Remove Tag

**Endpoint**: `DELETE /api/v1/gmail/emails/{email_id}/tags/{label_id}`

**Description**: Remove a label/tag from an email.

**Path Parameters**:
- `email_id`: Gmail message ID
- `label_id`: Gmail label ID

**Response**:
```json
{
  "success": true,
  "message": "Label removed successfully"
}
```

---

## Health & Status

### API Health Check

**Endpoint**: `GET /api/v1/health`

**Description**: Check if the API is running.

**Response**:
```json
{
  "status": "healthy",
  "version": "2.0.0",
  "timestamp": "2025-10-07T14:30:00Z"
}
```

### AI Service Health

**Endpoint**: `GET /api/v1/ai/health`

**Description**: Check if Ollama AI service is accessible.

**Response**:
```json
{
  "status": "healthy",
  "ollama_connected": true,
  "model": "llama3.1:8b",
  "version": "0.1.0"
}
```

---

## Error Responses

All endpoints follow consistent error response format:

```json
{
  "error": "Invalid request",
  "detail": "Email ID not found",
  "status_code": 404
}
```

### HTTP Status Codes

- **200 OK**: Request successful
- **201 Created**: Resource created successfully
- **400 Bad Request**: Invalid request parameters
- **401 Unauthorized**: Authentication required
- **403 Forbidden**: Insufficient permissions
- **404 Not Found**: Resource not found
- **429 Too Many Requests**: Rate limit exceeded
- **500 Internal Server Error**: Server error
- **503 Service Unavailable**: Service temporarily unavailable

---

## Rate Limiting

The API implements rate limiting to prevent abuse:

- **Default**: 100 requests per minute per IP
- **AI Endpoints**: 20 requests per minute (resource-intensive)
- **Batch Operations**: 10 requests per minute

Rate limit headers are included in responses:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1696694400
```

---

## Legacy API (Deprecated)

The legacy API (`/api/*`) is still supported but deprecated. Please migrate to V2 (`/api/v1/*`) for new integrations.

### Key Differences:
- Legacy uses direct router calls, V2 uses service layer
- V2 has better error handling and logging
- V2 supports response caching
- V2 has improved type safety with Pydantic v2

---

## SDK & Client Libraries

Currently, NEXUS provides a REST API. Official client libraries are planned for:

- Python SDK
- TypeScript/JavaScript SDK
- CLI tool

---

## Examples

### Complete Email Analysis Workflow

```bash
# 1. Get list of unread emails
curl http://localhost:8000/api/v1/gmail/emails?category=inbox

# 2. Analyze specific email
curl -X POST http://localhost:8000/api/v1/ai/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Project Update",
    "body": "The project is on track. Please review by Friday."
  }'

# 3. Generate reply
curl -X POST http://localhost:8000/api/v1/ai/generate-reply \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Project Update",
    "body": "The project is on track. Please review by Friday.",
    "tone": "professional"
  }'

# 4. Extract action items
curl -X POST http://localhost:8000/api/v1/ai/action-items \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Project Update",
    "body": "The project is on track. Please review by Friday."
  }'
```

---

## Support

For issues or questions about the API:

1. Check the [FAQ](FAQ.md)
2. Review [Installation Guide](guides/INSTALLATION_GUIDE.md)
3. Open an issue on GitHub
4. See [CONTRIBUTING.md](../CONTRIBUTING.md) for contribution guidelines

---

**Note**: All API endpoints require proper authentication. Ensure Gmail OAuth2 is configured before making requests. See [Installation Guide](guides/INSTALLATION_GUIDE.md) for setup instructions.
