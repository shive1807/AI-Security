
from security import SecurityScanner

class DocumentProcessor:

    def __init__(self):
        self.security_scanner = SecurityScanner()

    def process_document(self, content: str) -> dict:
        """
        Inspect document content and prepare it
        as untrusted data.
        """

        # Perform security inspection on the document content
        security_result = self.security_scanner.inspect_document(content)

        return {
            "content": content,
            "is_suspicious": not security_result.safe,
            "security_reason": security_result.reason,
            "trusted": False
        }
