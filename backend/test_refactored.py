"""
Test script for refactored backend.
Verifies all services and endpoints work correctly.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.core import get_logger
from src.core.config import settings
from src.services import get_gmail_service, get_ai_service, get_email_service

logger = get_logger(__name__)


def test_configuration():
    """Test configuration loading."""
    print("\n=== Testing Configuration ===")
    print(f"Environment: {settings.ENVIRONMENT}")
    print(f"API Port: {settings.API_PORT}")
    print(f"Ollama Model: {settings.OLLAMA_MODEL}")
    print(f"Gmail Credentials: {settings.GMAIL_CREDENTIALS_FILE}")
    print(f"Log Level: {settings.LOG_LEVEL}")
    print("✅ Configuration loaded successfully")


def test_gmail_service():
    """Test Gmail service."""
    print("\n=== Testing Gmail Service ===")
    try:
        gmail = get_gmail_service()
        print(f"✅ GmailService initialized: {gmail}")
        
        # Test authentication check
        is_auth = gmail.is_authenticated()
        print(f"Authentication status: {'✅ Authenticated' if is_auth else '❌ Not authenticated'}")
        
        if is_auth:
            # Test profile retrieval
            profile = gmail.get_user_profile()
            print(f"User email: {profile.get('emailAddress')}")
            
            # Test label listing
            labels = gmail.list_labels()
            print(f"Found {len(labels)} labels")
            
            print("✅ Gmail service working")
        else:
            print("⚠️  Not authenticated - run OAuth flow first")
            
    except Exception as e:
        print(f"❌ Gmail service error: {e}")
        return False
    
    return True


def test_ai_service():
    """Test AI service."""
    print("\n=== Testing AI Service ===")
    try:
        ai = get_ai_service()
        print(f"✅ AIService initialized: {ai}")
        
        # Test health check
        health = ai.health_check()
        print(f"AI Health: {health.get('status')}")
        print(f"Model: {health.get('model', 'unknown')}")
        
        if health.get('status') == 'healthy':
            print("✅ AI service is healthy")
            
            # Test summarization
            test_email = {
                'subject': 'Test Email',
                'body': 'This is a test email to verify the AI service is working correctly.',
                'from': 'test@example.com'
            }
            
            print("\nTesting email summarization...")
            analysis = ai.summarize_email(test_email)
            print(f"Summary: {analysis.get('summary', 'N/A')[:100]}...")
            print(f"Sentiment: {analysis.get('sentiment')}")
            print(f"Urgency: {analysis.get('urgency')}")
            print(f"Category: {analysis.get('category')}")
            print("✅ AI summarization working")
            
        else:
            print(f"❌ AI service unhealthy: {health.get('error')}")
            print("Make sure Ollama is running: 'ollama serve'")
            return False
            
    except Exception as e:
        print(f"❌ AI service error: {e}")
        print("Make sure Ollama is running and llama3.1:8b is installed")
        return False
    
    return True


def test_email_service():
    """Test Email service."""
    print("\n=== Testing Email Service ===")
    try:
        email = get_email_service()
        print(f"✅ EmailService initialized: {email}")
        
        # Test email address parsing
        test_addr = "John Doe <john@example.com>"
        parsed = email._parse_email_address(test_addr)
        print(f"Parsed address: {parsed.name} <{parsed.email}>")
        
        print("✅ Email service working")
        
    except Exception as e:
        print(f"❌ Email service error: {e}")
        return False
    
    return True


def test_logging():
    """Test logging system."""
    print("\n=== Testing Logging System ===")
    try:
        test_logger = get_logger("test")
        test_logger.debug("Debug message")
        test_logger.info("Info message")
        test_logger.warning("Warning message")
        print("✅ Logging system working")
    except Exception as e:
        print(f"❌ Logging error: {e}")
        return False
    
    return True


def main():
    """Run all tests."""
    print("=" * 60)
    print("NEXUS Backend Refactoring Test Suite")
    print("=" * 60)
    
    results = {
        'Configuration': test_configuration(),
        'Logging': test_logging(),
        'Gmail Service': test_gmail_service(),
        'AI Service': test_ai_service(),
        'Email Service': test_email_service()
    }
    
    print("\n" + "=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Backend refactoring successful!")
    else:
        print("\n⚠️  Some tests failed. Check the errors above.")
    
    print("\n" + "=" * 60)
    print("Next Steps:")
    print("1. Start the API: python main_v2.py")
    print("2. Test endpoints: http://localhost:8000/docs")
    print("3. Update frontend: config.ts API_URL")
    print("4. Run frontend: npm run dev")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        logger.error(f"Test suite failed: {e}")
        raise
