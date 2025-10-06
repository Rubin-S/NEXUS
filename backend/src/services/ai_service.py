"""
AI Service - Handles all AI/LLM operations using Ollama.
Clean interface with proper error handling and validation.
"""

import json
import re
from typing import Dict, List, Optional, Any

import ollama

from ..core import get_logger, OllamaException
from ..core.config import settings

logger = get_logger(__name__)


class AIService:
    """Service for AI/LLM operations with Ollama."""
    
    def __init__(self):
        """Initialize AI service."""
        self.model = settings.OLLAMA_MODEL
        self.base_url = settings.OLLAMA_BASE_URL
        self.timeout = settings.OLLAMA_TIMEOUT
        
        try:
            self.client = ollama.Client(host=self.base_url)
            logger.info(f"AIService initialized with model: {self.model}")
        except Exception as e:
            logger.error(f"Failed to initialize Ollama client: {e}")
            raise OllamaException(f"Failed to connect to Ollama: {str(e)}")
    
    def _generate(
        self,
        prompt: str,
        system: Optional[str] = None,
        max_tokens: int = 500,
        temperature: float = 0.7
    ) -> str:
        """
        Generate text using Ollama.
        
        Args:
            prompt: User prompt
            system: System message
            max_tokens: Maximum tokens to generate
            temperature: Temperature for generation (0.0-1.0)
            
        Returns:
            Generated text
        """
        try:
            messages = []
            if system:
                messages.append({"role": "system", "content": system})
            messages.append({"role": "user", "content": prompt})
            
            response = self.client.chat(
                model=self.model,
                messages=messages,
                options={
                    "num_predict": max_tokens,
                    "temperature": temperature,
                    "top_k": 40,
                    "top_p": 0.9
                }
            )
            
            logger.debug(f"Generated response with {len(response['message']['content'])} chars")
            return response['message']['content']
        except Exception as e:
            logger.error(f"Generation failed: {e}")
            raise OllamaException(f"Failed to generate text: {str(e)}")
    
    def _extract_json(self, text: str) -> Dict[str, Any]:
        """
        Extract JSON from text response.
        
        Args:
            text: Text containing JSON
            
        Returns:
            Parsed JSON dict
        """
        try:
            # Try direct parse first
            return json.loads(text)
        except json.JSONDecodeError:
            # Try to extract JSON with regex
            json_match = re.search(r'\{.*\}', text, re.DOTALL)
            if json_match:
                try:
                    return json.loads(json_match.group())
                except json.JSONDecodeError as e:
                    logger.warning(f"Failed to parse extracted JSON: {e}")
                    raise
            raise ValueError("No valid JSON found in response")
    
    def summarize_email(self, email: Dict[str, str]) -> Dict[str, Any]:
        """
        Summarize an email using AI.
        
        Args:
            email: Dict with subject, body, from fields
            
        Returns:
            Analysis dict with summary, sentiment, urgency, etc.
        """
        subject = email.get('subject', '')
        body = email.get('body', email.get('snippet', ''))
        sender = email.get('from', '')
        
        # Limit body length for faster processing
        body_preview = body[:500] + ("..." if len(body) > 500 else "")
        
        prompt = f"""Email from {sender}:
Subject: {subject}
Body: {body_preview}

Respond with JSON only:
{{
  "summary": "2-sentence summary",
  "key_points": ["point1", "point2", "point3"],
  "sentiment": "positive|neutral|negative",
  "urgency": "low|medium|high",
  "action_required": true|false,
  "category": "work|personal|social|promotional|other",
  "intent": "inform|request|question|other"
}}"""
        
        system = "You are an expert email analyst. Always respond with valid JSON only."
        
        try:
            response = self._generate(prompt, system, max_tokens=300)
            result = self._extract_json(response)
            
            logger.info(f"Summarized email: {result.get('category')}, {result.get('urgency')}")
            return result
        except Exception as e:
            logger.error(f"Email summarization failed: {e}")
            # Return fallback response
            return {
                "summary": body[:200] + "...",
                "key_points": [],
                "sentiment": "neutral",
                "urgency": "medium",
                "action_required": False,
                "category": "other",
                "intent": "inform",
                "error": str(e)
            }
    
    def generate_reply(
        self,
        email: Dict[str, str],
        tone: str = "professional",
        context: Optional[str] = None
    ) -> str:
        """
        Generate a reply to an email.
        
        Args:
            email: Dict with subject, body, from fields
            tone: Reply tone (professional, friendly, brief, formal)
            context: Additional context for reply
            
        Returns:
            Generated reply text
        """
        subject = email.get('subject', '')
        body = email.get('body', email.get('snippet', ''))
        sender = email.get('from', '')
        
        tone_instructions = {
            "professional": "Write a professional, courteous response.",
            "friendly": "Write a warm, friendly response.",
            "brief": "Write a very brief, to-the-point response (2-3 sentences max).",
            "formal": "Write a formal, business-appropriate response."
        }
        
        body_preview = body[:300] + ("..." if len(body) > 300 else "")
        
        prompt = f"""Reply to: {sender}
Re: {subject}
Original: {body_preview}

{tone_instructions.get(tone, tone_instructions['professional'])}"""
        
        if context:
            prompt += f"\nAdditional context: {context}"
        
        prompt += "\n\nWrite 2-3 paragraphs max. No signature."
        
        try:
            reply = self._generate(prompt, max_tokens=400, temperature=0.8)
            logger.info(f"Generated {tone} reply with {len(reply)} chars")
            return reply.strip()
        except Exception as e:
            logger.error(f"Reply generation failed: {e}")
            raise OllamaException(f"Failed to generate reply: {str(e)}")
    
    def generate_smart_replies(
        self,
        email: Dict[str, str],
        num_replies: int = 3
    ) -> List[str]:
        """
        Generate Gmail-style quick reply suggestions.
        
        Args:
            email: Dict with subject, body, from fields
            num_replies: Number of replies to generate (1-5)
            
        Returns:
            List of short reply suggestions
        """
        subject = email.get('subject', '')
        body = email.get('body', email.get('snippet', ''))
        
        body_preview = body[:200] + ("..." if len(body) > 200 else "")
        
        prompt = f"""Email:
Subject: {subject}
Body: {body_preview}

Generate {num_replies} very short (5-10 words) contextual replies.
Format: Just the replies, numbered 1-{num_replies}, nothing else."""
        
        system = "You generate short, natural email replies like Gmail's Smart Reply."
        
        try:
            response = self._generate(prompt, system, max_tokens=150, temperature=0.9)
            
            # Parse numbered replies
            replies = []
            for line in response.split('\n'):
                # Remove numbering and clean up
                clean_line = re.sub(r'^\d+[\.\)]\s*', '', line.strip())
                clean_line = clean_line.strip('"\'')
                if clean_line and len(clean_line) < 100:
                    replies.append(clean_line)
            
            # Fallback replies if parsing failed
            if not replies:
                replies = [
                    "Thanks for reaching out!",
                    "Got it, I'll take a look.",
                    "Can we discuss this later?"
                ]
            
            logger.info(f"Generated {len(replies)} smart replies")
            return replies[:num_replies]
        except Exception as e:
            logger.error(f"Smart reply generation failed: {e}")
            # Return generic fallbacks
            return [
                "Thanks for the message!",
                "I'll get back to you soon.",
                "Understood, thank you!"
            ][:num_replies]
    
    def extract_action_items(self, email: Dict[str, str]) -> List[str]:
        """
        Extract action items from an email.
        
        Args:
            email: Dict with subject, body fields
            
        Returns:
            List of action items
        """
        body = email.get('body', email.get('snippet', ''))
        body_preview = body[:600] + ("..." if len(body) > 600 else "")
        
        prompt = f"""Extract action items from this email:

{body_preview}

List each action item on a new line, numbered. Only include clear, actionable tasks."""
        
        system = "You extract clear action items from emails. Be concise."
        
        try:
            response = self._generate(prompt, system, max_tokens=300)
            
            # Parse action items
            actions = []
            for line in response.split('\n'):
                clean_line = re.sub(r'^\d+[\.\)]\s*', '', line.strip())
                clean_line = clean_line.strip('-•*')
                if clean_line and len(clean_line) > 10:
                    actions.append(clean_line)
            
            logger.info(f"Extracted {len(actions)} action items")
            return actions
        except Exception as e:
            logger.error(f"Action extraction failed: {e}")
            return []
    
    def categorize_batch(
        self,
        emails: List[Dict[str, str]]
    ) -> Dict[str, List[str]]:
        """
        Categorize multiple emails into categories.
        
        Args:
            emails: List of email dicts
            
        Returns:
            Dict mapping categories to email IDs
        """
        categories = {
            "urgent": [],
            "important": [],
            "routine": [],
            "promotional": [],
            "social": []
        }
        
        for email in emails[:50]:  # Limit to 50 emails
            try:
                analysis = self.summarize_email(email)
                urgency = analysis.get('urgency', 'medium')
                category = analysis.get('category', 'other')
                email_id = email.get('id', '')
                
                if urgency == 'high':
                    categories['urgent'].append(email_id)
                elif category == 'work':
                    categories['important'].append(email_id)
                elif category == 'promotional':
                    categories['promotional'].append(email_id)
                elif category in ['social', 'personal']:
                    categories['social'].append(email_id)
                else:
                    categories['routine'].append(email_id)
            except Exception as e:
                logger.warning(f"Failed to categorize email {email.get('id')}: {e}")
                categories['routine'].append(email.get('id', ''))
        
        logger.info(f"Categorized {len(emails)} emails")
        return categories
    
    def detect_intent(self, text: str) -> str:
        """
        Detect the intent of a message.
        
        Args:
            text: Message text
            
        Returns:
            Detected intent (inform, request, question, complaint, other)
        """
        text_preview = text[:300] + ("..." if len(text) > 300 else "")
        
        prompt = f"""What is the intent of this message? Reply with ONE word only: inform, request, question, complaint, or other.

Message: {text_preview}

Intent:"""
        
        try:
            response = self._generate(prompt, max_tokens=10, temperature=0.3)
            intent = response.strip().lower()
            
            valid_intents = ['inform', 'request', 'question', 'complaint', 'other']
            if intent in valid_intents:
                logger.debug(f"Detected intent: {intent}")
                return intent
            return 'other'
        except Exception as e:
            logger.error(f"Intent detection failed: {e}")
            return 'other'
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check if Ollama is healthy and responsive.
        
        Returns:
            Health check result dict
        """
        try:
            response = self._generate(
                "Say 'OK' if you're working",
                max_tokens=20,
                temperature=0.1
            )
            
            return {
                "status": "healthy",
                "model": self.model,
                "response": response[:50]
            }
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            return {
                "status": "unhealthy",
                "error": str(e),
                "message": "Make sure Ollama is running: 'ollama serve'"
            }


# Singleton instance
_ai_service: Optional[AIService] = None


def get_ai_service() -> AIService:
    """
    Get singleton instance of AIService.
    
    Returns:
        AIService instance
    """
    global _ai_service
    if _ai_service is None:
        _ai_service = AIService()
    return _ai_service
