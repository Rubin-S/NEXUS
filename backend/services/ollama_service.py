"""
Ollama AI Service (Legacy)
Provides AI-powered email analysis using local Ollama LLM models.

This is the legacy service used by main.py.
For new development, use src/services/ai_service.py with main_v2.py.

Features:
- Email summarization with sentiment analysis
- Reply generation with tone control
- Action item extraction
- Batch email categorization
- Smart reply suggestions (Gmail-style)
- Intent detection
"""

import logging
from typing import List, Dict, Optional
import json
import re

import ollama

logger = logging.getLogger(__name__)


class OllamaService:
    """
    Legacy Ollama service for AI-powered email operations.
    
    Attributes:
        model: Ollama model name (default: gemma3:latest)
        client: Ollama client instance
        
    Note:
        Uses gemma3:latest (3.3GB) for faster responses.
        Alternative models: mistral:latest, llama3:latest, llama3.1:8b
    """
    
    def __init__(self, model: str = "gemma3:latest"):
        """
        Initialize Ollama service.
        
        Args:
            model: Name of the Ollama model to use
        """
        self.model = model
        self.client = ollama.Client()
        logger.info(f"OllamaService initialized with model: {model}")
    
    def generate(
        self,
        prompt: str,
        system: Optional[str] = None,
        max_tokens: int = 500
    ) -> str:
        """
        Generate text using Ollama with optimization.
        
        Args:
            prompt: User prompt text
            system: Optional system message for context
            max_tokens: Maximum tokens to generate (default: 500)
            
        Returns:
            Generated text response
            
        Raises:
            Exception: If Ollama generation fails
        """
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        
        response = self.client.chat(
            model=self.model, 
            messages=messages,
            options={
                "num_predict": max_tokens,
                "temperature": 0.7,
                "top_k": 40,
                "top_p": 0.9
            }
        )
        return response['message']['content']
    
    def summarize_email(self, email_content: Dict) -> Dict:
        """
        Summarize an email with AI-powered analysis.
        
        Args:
            email_content: Dict with 'subject', 'body', 'from' fields
            
        Returns:
            Dict containing:
                - summary: Brief 2-sentence summary
                - key_points: List of key points
                - sentiment: positive/neutral/negative
                - urgency: low/medium/high
                - action_required: boolean
                - category: email category
                - intent: email intent
                - error: error message (if parsing fails)
        """
        subject = email_content.get('subject', '')
        body = email_content.get('body', '')
        sender = email_content.get('from', '')
        
        prompt = f"""Email from {sender}:
Subject: {subject}
Body: {body[:500]}...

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
        
        system = "You are an expert email analyst. Always respond with valid JSON."
        
        try:
            response = self.generate(prompt, system)
            
            # Extract JSON from response (handles markdown-wrapped JSON)
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                result = json.loads(json_match.group())
            else:
                result = json.loads(response)
            
            logger.debug(f"Email summarized: {result.get('category')}, {result.get('urgency')}")
            return result
            
        except Exception as e:
            logger.error(f"Email summarization failed: {e}")
            return {
                "summary": body[:200] + "...",
                "error": str(e),
                "sentiment": "neutral",
                "urgency": "medium",
                "action_required": False,
                "category": "other",
                "intent": "inform"
            }
    
    def generate_reply(
        self,
        email_content: Dict,
        tone: str = "professional"
    ) -> str:
        """
        Generate a reply to an email with specified tone.
        
        Args:
            email_content: Dict with 'subject', 'body', 'from' fields
            tone: Reply tone (professional/friendly/brief/formal)
            
        Returns:
            Generated reply text
        """
        subject = email_content.get('subject', '')
        body = email_content.get('body', '')
        sender = email_content.get('from', '')
        
        tone_instructions = {
            "professional": "Write a professional, courteous response.",
            "friendly": "Write a warm, friendly response.",
            "brief": "Write a very brief, to-the-point response (2-3 sentences max).",
            "formal": "Write a formal, business-appropriate response."
        }
        
        # Shorter prompt for faster reply generation
        prompt = f"""Reply to: {sender}
Re: {subject}
Original: {body[:300]}...

{tone_instructions.get(tone, tone_instructions['professional'])}
Write 2-3 paragraphs max. No signature."""

        return self.generate(prompt)
    
    def extract_action_items(self, email_content: Dict) -> List[str]:
        """
        Extract actionable items from email content.
        
        Args:
            email_content: Dict with 'body' field
            
        Returns:
            List of action item strings
        """
        body = email_content.get('body', '')
        
        # Shorter prompt for faster extraction
        prompt = f"""Extract action items from: {body[:400]}

List as:
- Action 1
- Action 2
(or "None" if no actions)"""
        
        response = self.generate(prompt)
        
        # Parse action items
        action_items = []
        for line in response.split('\n'):
            line = line.strip()
            if line.startswith('-') or line.startswith('*'):
                action_items.append(line.lstrip('-* ').strip())
        
        return action_items
    
    def categorize_batch(self, emails: List[Dict]) -> Dict[str, List[Dict]]:
        """
        Categorize multiple emails into priority groups.
        
        Args:
            emails: List of email dicts to categorize
            
        Returns:
            Dict mapping category names to lists of categorized emails:
                - urgent: High urgency emails
                - important: Action-required emails
                - routine: Normal emails
                - promotional: Marketing/promotional emails
                - social: Social/personal emails
        """
        categories = {
            "urgent": [],
            "important": [],
            "routine": [],
            "promotional": [],
            "social": []
        }
        
        for email in emails:
            analysis = self.summarize_email(email)
            
            # Categorize based on analysis
            if analysis.get('urgency') == 'high':
                categories['urgent'].append({**email, 'analysis': analysis})
            elif analysis.get('action_required'):
                categories['important'].append({**email, 'analysis': analysis})
            elif analysis.get('category') == 'promotional':
                categories['promotional'].append({**email, 'analysis': analysis})
            elif analysis.get('category') == 'social':
                categories['social'].append({**email, 'analysis': analysis})
            else:
                categories['routine'].append({**email, 'analysis': analysis})
        
        return categories
    
    def detect_intent(self, email_body: str) -> str:
        """
        Detect the primary intent of an email.
        
        Args:
            email_body: Email body text
            
        Returns:
            Intent category: question, request, information, complaint,
            appreciation, meeting, follow_up, or other
        """
        prompt = f"""What is the primary intent of this email? Choose ONE:
- question: The sender is asking a question
- request: The sender is requesting something
- information: The sender is providing information
- complaint: The sender is complaining
- appreciation: The sender is thanking or appreciating
- meeting: The sender wants to schedule or discuss a meeting
- follow_up: This is a follow-up email
- other: None of the above

Email: {email_body}

Respond with just the intent category (one word)."""
        
        response = self.generate(prompt).strip().lower()
        valid_intents = ['question', 'request', 'information', 'complaint', 'appreciation', 'meeting', 'follow_up', 'other']
        
        for intent in valid_intents:
            if intent in response:
                return intent
        
        return 'other'
    
    def generate_smart_replies(self, email_content: Dict) -> List[str]:
        """
        Generate Gmail-style smart reply suggestions.
        
        Args:
            email_content: Dict with 'subject', 'body', 'from' fields
            
        Returns:
            List of 3-4 short reply suggestions (5-10 words each)
        """
        subject = email_content.get('subject', '')
        body = email_content.get('body', '')[:400]
        sender = email_content.get('from', '')
        
        prompt = f"""Generate 3-4 very short reply suggestions for this email (like Gmail smart replies).

From: {sender}
Subject: {subject}
Body: {body}

Rules:
- Each reply must be 5-10 words maximum
- Make them contextual and natural
- Cover different response types (agree, decline, ask question, acknowledge)
- No quotes, just the text

Example format:
Thanks, I'll review this today.
Got it, will follow up soon.
Can we discuss this tomorrow?
Sounds good!

Now generate 3-4 replies for the email above (one per line):"""
        
        try:
            response = self.generate(prompt, max_tokens=150)
            
            # Parse replies (one per line)
            replies = []
            for line in response.split('\n'):
                line = line.strip()
                # Remove numbering, bullets, quotes
                line = re.sub(r'^[\d\.\-\*\"\']+ *', '', line)
                line = line.strip('"\'')
                
                # Only keep short replies (5-15 words, 10-80 chars)
                if line and 10 <= len(line) <= 80 and len(line.split()) <= 15:
                    replies.append(line)
                
                if len(replies) >= 4:
                    break
            
            # Ensure we have at least 3 replies (fallback)
            if len(replies) < 3:
                replies = [
                    "Thanks for reaching out!",
                    "Got it, I'll take a look.",
                    "Can we discuss this later?"
                ]
            
            return replies[:4]
            
        except Exception as e:
            logger.error(f"Smart reply generation failed: {e}")
            return [
                "Thanks, I'll review this.",
                "Got it!",
                "Let me get back to you."
            ]
    
    def smart_search(self, query: str, emails: List[Dict]) -> List[Dict]:
        """
        Perform semantic search through emails using AI.
        
        Args:
            query: Search query string
            emails: List of email dicts to search
            
        Returns:
            List of emails ranked by relevance to query
        """
        prompt = f"""Given this search query: "{query}"

Which of these email subjects are most relevant? Rank them by relevance.

Emails:
{chr(10).join([f"{i+1}. {email.get('subject', 'No subject')}" for i, email in enumerate(emails)])}

Respond with just the numbers of the most relevant emails, comma-separated (e.g., "3,1,5")
"""
        
        response = self.generate(prompt)
        
        try:
            indices = [int(x.strip()) - 1 for x in response.split(',') if x.strip().isdigit()]
            return [emails[i] for i in indices if 0 <= i < len(emails)]
        except Exception as e:
            logger.error(f"Smart search parsing failed: {e}")
            return emails[:5]


# Singleton instance for backward compatibility
ollama_service = OllamaService()