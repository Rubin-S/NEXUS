from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from services.ollama_service import ollama_service

router = APIRouter()

class ProcessRequest(BaseModel):
    emails: List[dict]
    auto_categorize: bool = True
    generate_summaries: bool = True

@router.post("/process")
async def process_emails(request: ProcessRequest):
    """Process emails with AI: summarize, categorize, extract actions"""
    try:
        results = []
        
        for email in request.emails:
            processed = {
                "id": email.get("id"),
                "original": email
            }
            
            if request.generate_summaries:
                processed["analysis"] = ollama_service.summarize_email(email)
            
            if request.auto_categorize:
                intent = ollama_service.detect_intent(email.get("body", ""))
                processed["intent"] = intent
            
            # Extract action items
            actions = ollama_service.extract_action_items(email)
            if actions:
                processed["action_items"] = actions
            
            results.append(processed)
        
        # Categorize all emails
        if request.auto_categorize:
            categories = ollama_service.categorize_batch(request.emails)
            return {
                "processed_emails": results,
                "categories": categories,
                "stats": {
                    "total": len(results),
                    "with_actions": sum(1 for r in results if r.get("action_items")),
                    "urgent": len(categories.get("urgent", [])),
                    "important": len(categories.get("important", []))
                }
            }
        
        return {"processed_emails": results}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")