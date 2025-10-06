"""
AI Router (Legacy)
Endpoints for AI-powered email analysis using Ollama.

This router is used by the legacy backend (main.py).
For new development, use src/api/v1/endpoints/ai.py with main_v2.py.

Endpoints:
    POST /api/ai/summarize - Summarize email with sentiment analysis
    POST /api/ai/generate-reply - Generate reply with tone control
    POST /api/ai/action-items - Extract actionable items
    POST /api/ai/batch-analyze - Categorize multiple emails
    POST /api/ai/detect-intent - Detect email intent
    POST /api/ai/smart-replies - Generate quick reply suggestions
    GET /api/ai/health - Check AI service health
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict
from typing import List
import logging

from services.ollama_service import ollama_service

logger = logging.getLogger(__name__)
router = APIRouter()

class EmailContent(BaseModel):
    """Email content model for AI operations."""
    id: str
    subject: str
    body: str
    from_: str = ""
    
    model_config = ConfigDict(populate_by_name=True, fields={'from_': 'from'})


class ReplyRequest(BaseModel):
    """Request model for reply generation."""
    email: EmailContent
    tone: str = "professional"


class BatchAnalysisRequest(BaseModel):
    """Request model for batch email analysis."""
    emails: List[EmailContent]

@router.post("/summarize")
async def summarize_email(email: EmailContent):
    """
    Summarize a single email using AI.
    
    Provides:
    - 2-sentence summary
    - Key points extraction
    - Sentiment analysis (positive/neutral/negative)
    - Urgency level (low/medium/high)
    - Action required flag
    - Email category
    - Intent detection
    
    Args:
        email: Email content with id, subject, body, from fields
        
    Returns:
        Analysis dict with all extracted information
        
    Raises:
        HTTPException: If summarization fails
    """
    try:
        email_dict = email.dict(by_alias=True)
        analysis = ollama_service.summarize_email(email_dict)
        logger.info(f"Email {email.id} summarized successfully")
        return analysis
    except Exception as e:
        logger.error(f"Summarization failed for email {email.id}: {e}")
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")

@router.post("/generate-reply")
async def generate_reply(request: ReplyRequest):
    """
    Generate a reply to an email with specified tone.
    
    Supported tones:
    - professional: Formal, business-appropriate response
    - friendly: Warm, casual response
    - brief: Very short, to-the-point response (2-3 sentences)
    - formal: Highly formal, ceremonious response
    
    Args:
        request: Reply request with email content and tone
        
    Returns:
        Generated reply text with tone information
        
    Raises:
        HTTPException: If reply generation fails
    """
    try:
        email_dict = request.email.dict(by_alias=True)
        reply = ollama_service.generate_reply(email_dict, request.tone)
        logger.info(f"Reply generated for email {request.email.id} with tone: {request.tone}")
        return {"reply": reply, "tone": request.tone}
    except Exception as e:
        logger.error(f"Reply generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"Reply generation failed: {str(e)}")

@router.post("/action-items")
async def extract_actions(email: EmailContent):
    """
    Extract actionable items from an email.
    
    Identifies tasks, todos, and action items that require user attention.
    
    Args:
        email: Email content to analyze
        
    Returns:
        List of action items with count
        
    Raises:
        HTTPException: If extraction fails
    """
    try:
        email_dict = email.dict(by_alias=True)
        actions = ollama_service.extract_action_items(email_dict)
        logger.info(f"Extracted {len(actions)} action items from email {email.id}")
        return {"action_items": actions, "count": len(actions)}
    except Exception as e:
        logger.error(f"Action extraction failed: {e}")
        raise HTTPException(status_code=500, detail=f"Action extraction failed: {str(e)}")

@router.post("/batch-analyze")
async def batch_analyze(request: BatchAnalysisRequest):
    """
    Analyze and categorize multiple emails in batch.
    
    Categories emails into:
    - urgent: High priority, immediate attention required
    - important: Action required
    - routine: Normal priority
    - promotional: Marketing/promotional content
    - social: Personal/social emails
    
    Args:
        request: Batch analysis request with list of emails
        
    Returns:
        Categorized emails with summary counts
        
    Raises:
        HTTPException: If batch analysis fails
    """
    try:
        emails_dict = [e.dict(by_alias=True) for e in request.emails]
        categories = ollama_service.categorize_batch(emails_dict)
        
        logger.info(f"Batch analyzed {len(request.emails)} emails")
        return {
            "categories": categories,
            "summary": {
                "urgent": len(categories['urgent']),
                "important": len(categories['important']),
                "routine": len(categories['routine']),
                "promotional": len(categories['promotional']),
                "social": len(categories['social'])
            }
        }
    except Exception as e:
        logger.error(f"Batch analysis failed: {e}")
        raise HTTPException(status_code=500, detail=f"Batch analysis failed: {str(e)}")

@router.post("/detect-intent")
async def detect_intent(email: EmailContent):
    """
    Detect the primary intent of an email.
    
    Possible intents:
    - question: Sender is asking a question
    - request: Sender is requesting something
    - information: Sender is providing information
    - complaint: Sender is complaining
    - appreciation: Sender is thanking/appreciating
    - meeting: Sender wants to schedule/discuss meeting
    - follow_up: This is a follow-up email
    - other: None of the above
    
    Args:
        email: Email content to analyze
        
    Returns:
        Detected intent category
        
    Raises:
        HTTPException: If intent detection fails
    """
    try:
        intent = ollama_service.detect_intent(email.body)
        logger.info(f"Detected intent '{intent}' for email {email.id}")
        return {"intent": intent}
    except Exception as e:
        logger.error(f"Intent detection failed: {e}")
        raise HTTPException(status_code=500, detail=f"Intent detection failed: {str(e)}")

@router.post("/smart-replies")
async def generate_smart_replies(email: EmailContent):
    """
    Generate Gmail-style quick reply suggestions.
    
    Generates 3-4 short, contextual reply options (5-10 words each).
    Suggestions cover different response types (agree, decline, ask, acknowledge).
    
    Args:
        email: Email content to generate replies for
        
    Returns:
        List of smart reply suggestions with count
        
    Raises:
        HTTPException: If smart reply generation fails
    """
    try:
        email_dict = email.dict(by_alias=True)
        replies = ollama_service.generate_smart_replies(email_dict)
        logger.info(f"Generated {len(replies)} smart replies for email {email.id}")
        return {"replies": replies, "count": len(replies)}
    except Exception as e:
        logger.error(f"Smart reply generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"Smart reply generation failed: {str(e)}")

@router.get("/health")
async def check_ai_health():
    """
    Check if Ollama AI service is running and responsive.
    
    Performs a simple generation test to verify Ollama connectivity.
    
    Returns:
        Health status with model information
        
    Raises:
        HTTPException: If health check fails
    """
    try:
        test_response = ollama_service.generate("Say 'OK' if you're working")
        logger.info("AI health check passed")
        return {
            "status": "healthy",
            "model": ollama_service.model,
            "response": test_response[:50]
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "message": "Make sure Ollama is running: 'ollama serve'"
        }