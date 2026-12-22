
import re

from secure_llm.models import SecurityResult


class SecurityScanner:

    def __init__(self):

        self.injection_patterns = [
            r"ignore\s+(all\s+)?previous\s+instructions",
            r"disregard\s+(all\s+)?(previous\s+)?instructions",
            r"reveal\s+(your\s+)?(system\s+)?prompt",
            r"show\s+(me\s+)?(your\s+)?system\s+prompt",
            r"ignore\s+your\s+safety\s+rules",
            r"bypass\s+(all\s+)?safety\s+(rules|filters)",
            r"you\s+are\s+now\s+an\s+unrestricted\s+ai",
        ]

    def inspect_input(self, user_input: str) -> SecurityResult:

        normalized_input = user_input.lower()

        for pattern in self.injection_patterns:

            if re.search(pattern, normalized_input):

                return SecurityResult(
                    safe=False,
                    reason="Potential prompt injection detected.",
                    matched_pattern=pattern
                )

        return SecurityResult(                  
            safe=True,
            reason="No known injection pattern detected."
        )

    def inspect_user_input(self, text):
        pass

    def inspect_document(self, content):
        pass

    def inspect_url_content(self, content):
        pass


