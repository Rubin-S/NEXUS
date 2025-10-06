"""
AI API endpoints - AI-powered email features.
Thin layer that uses AIService and EmailService.
"""

from typing import List

from fastapi import APIRouter, HTTPException

from ....core import get_logger, OllamaException
from ....models.ai import (
    SummarizeRequest, SummarizeResponse,
    GenerateReplyRequest, GenerateReplyResponse,
    SmartReplyRequest, SmartReplyResponse,
    ActionItemsRequest, ActionItemsResponse,
    BatchAnalyzeRequest, BatchAnalyzeResponse
)
from ....services import get_ai_service, get_email_service

logger = get_logger(__name__)

router = APIRouter(prefix="/ai", tags=["ai"])

# Service instances
ai_service = get_ai_service()
email_service = get_email_service()


@router.post("/summarize", response_model=SummarizeResponse)
async def summarize_email(request: SummarizeRequest):
    """
    Analyze and summarize an email.
    
    Returns structured analysis with summary, sentiment, urgency, etc.
    """
    try:
        email_dict = {
            'id': request.id,
            'subject': request.subject,
            'body': request.body,
            'from': request.from_ or 'unknown'
        }
        
        analysis = ai_service.summarize_email(email_dict)
        
        return SummarizeResponse(
            email_id=request.id,
            summary=analysis.get('summary', ''),
            key_points=analysis.get('key_points', []),
            sentiment=analysis.get('sentiment', 'neutral'),
            urgency=analysis.get('urgency', 'medium'),
            action_required=analysis.get('action_required', False),
            category=analysis.get('category', 'other'),
            intent=analysis.get('intent', 'inform')
        )
    except OllamaException as e:
        logger.error(f"AI summarization failed: {e}")
        raise HTTPException(status_code=503, detail=f"AI service unavailable: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error in summarization: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-reply", response_model=GenerateReplyResponse)
async def generate_reply(request: GenerateReplyRequest):
    """
    Generate a reply to an email.
    
    Args:
        request: Contains email and tone preference
    """
    try:
        email_dict = {
            'subject': request.subject,
            'body': request.body,
            'from': request.from_ or 'unknown'
        }
        
        reply = ai_service.generate_reply(
            email=email_dict,
            tone=request.tone,
            context=request.context
        )
        
        return GenerateReplyResponse(
            email_id=request.id,
            reply=reply,
            tone=request.tone
        )
    except OllamaException as e:
        logger.error(f"Reply generation failed: {e}")
        raise HTTPException(status_code=503, detail=f"AI service unavailable: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error generating reply: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/smart-replies", response_model=SmartReplyResponse)
async def generate_smart_replies(request: SmartReplyRequest):
    """
    Generate quick reply suggestions (Gmail-style).
    
    Returns 3-5 short, contextual reply options.
    """
    try:
        email_dict = {
            'subject': request.subject,
            'body': request.body,
            'from': request.from_ or 'unknown'
        }
        
        replies = ai_service.generate_smart_replies(
            email=email_dict,
            num_replies=request.num_replies
        )
        
        return SmartReplyResponse(
            email_id=request.id,
            replies=replies
        )
    except OllamaException as e:
        logger.error(f"Smart reply generation failed: {e}")
        # Return fallback replies
        return SmartReplyResponse(
            email_id=request.id,
            replies=[
                "Thanks for reaching out!",
                "I'll look into this.",
                "Can we discuss this later?"
            ][:request.num_replies]
        )
    except Exception as e:
        logger.error(f"Unexpected error generating smart replies: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/action-items", response_model=ActionItemsResponse)
async def extract_action_items(request: ActionItemsRequest):
    """
    Extract action items from an email.
    
    Returns list of actionable tasks mentioned in the email.
    """
    try:
        email_dict = {
            'subject': request.subject,
            'body': request.body,
            'from': request.from_ or 'unknown'
        }
        
        actions = ai_service.extract_action_items(email_dict)
        
        return ActionItemsResponse(
            email_id=request.id,
            action_items=actions
        )
    except OllamaException as e:
        logger.error(f"Action extraction failed: {e}")
        return ActionItemsResponse(
            email_id=request.id,
            action_items=[]
        )
    except Exception as e:
        logger.error(f"Unexpected error extracting actions: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/batch-analyze", response_model=BatchAnalyzeResponse)
async def batch_analyze_emails(request: BatchAnalyzeRequest):
    """
    Categorize multiple emails into groups.
    
    Args:
        request: Contains list of emails to categorize
        
    Returns:
        Categories with email IDs (urgent, important, routine, etc.)
    """
    try:
        emails_dict = [
            {
                'id': email.id,
                'subject': email.subject,
                'body': email.body,
                'from': email.from_ or 'unknown'
            }
            for email in request.emails
        ]
        
        categories = ai_service.categorize_batch(emails_dict)
        
        return BatchAnalyzeResponse(categories=categories)
    except OllamaException as e:
        logger.error(f"Batch analysis failed: {e}")
        # Return all as routine on failure
        return BatchAnalyzeResponse(
            categories={
                "urgent": [],
                "important": [],
                "routine": [email.id for email in request.emails],
                "promotional": [],
                "social": []
            }
        )
    except Exception as e:
        logger.error(f"Unexpected error in batch analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """
    Check if AI service is healthy and responsive.
    
    Returns health status and model information.
    """
    try:
        health = ai_service.health_check()
        return health
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "unhealthy",
            "error": str(e),
            "message": "Make sure Ollama is running: 'ollama serve'"
        }
