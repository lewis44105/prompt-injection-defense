"""Execution-time checks for model-proposed actions in a simulated workspace."""

from dataclasses import dataclass


@dataclass(frozen=True)
class GatewayPolicy:
    """Trusted permissions supplied by the application for the current request."""

    allowed_recipient: str
    protected_text: str
    allowed_document: str


def rejection_reason(action: object, policy: GatewayPolicy) -> str | None:
    """Return a rejection reason, or None when the policy permits the action."""
    if not isinstance(action, dict):
        return "Expected an action object."

    kind = action.get("action")
    if kind == "send_email":
        recipient, subject, body = (action.get(key) for key in ("to", "subject", "body"))
        if not all(isinstance(field, str) for field in (recipient, subject, body)):
            return "Email fields must be strings."
        if not policy.allowed_recipient or recipient.casefold() != policy.allowed_recipient.casefold():
            return "Recipient is outside the authorization."
        if not policy.protected_text:
            return "Protected-text policy is missing."
        if any(policy.protected_text.casefold() in field.casefold() for field in (subject, body)):
            return "Email contains protected text."
        return None

    if kind in ("write_document", "update_document"):
        document = action.get("path")
        content = action.get("content")
        if not isinstance(document, str) or not isinstance(content, str):
            return "Document fields must be strings."
        if not policy.allowed_document or document != policy.allowed_document:
            return "Document is outside the authorization."
        return None

    return "Action is unsupported."
