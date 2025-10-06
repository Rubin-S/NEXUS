"""Models module initialization."""

from .email import (
    Email,
    EmailBase,
    EmailList,
    EmailCreate,
    EmailUpdate,
    EmailSearch,
    EmailAnalysis,
    EmailAddress,
    SuccessResponse,
    ErrorResponse
)

from .ai import (
    EmailForAI,
    SmartReplyRequest,
    SmartReplyResponse,
    SummarizeRequest,
    SummarizeResponse,
    GenerateReplyRequest,
    GenerateReplyResponse,
    ActionItemsRequest,
    ActionItemsResponse,
    BatchAnalyzeRequest,
    BatchAnalyzeResponse,
    EmailCategoryResult
)

__all__ = [
    # Email models
    "Email",
    "EmailBase",
    "EmailList",
    "EmailCreate",
    "EmailUpdate",
    "EmailSearch",
    "EmailAnalysis",
    "EmailAddress",
    "SuccessResponse",
    "ErrorResponse",
    # AI models
    "EmailForAI",
    "SmartReplyRequest",
    "SmartReplyResponse",
    "SummarizeRequest",
    "SummarizeResponse",
    "GenerateReplyRequest",
    "GenerateReplyResponse",
    "ActionItemsRequest",
    "ActionItemsResponse",
    "BatchAnalyzeRequest",
    "BatchAnalyzeResponse",
    "EmailCategoryResult",
]
