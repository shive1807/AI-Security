from secure_llm.files.access import FileAccessController
from secure_llm.documents.processor import DocumentProcessor

class FileTools:
    def __init__(self):
        self.file_access_controller = FileAccessController()
        self.document_processor = DocumentProcessor()

    def read_document(self, file_path: str, user):
        try:
            # Step 1: Read only if the user is authorized
            content = self.file_access_controller.read_file(file_path, user)

            # Step 2: Inspect the document content
            inspection = self.document_processor.process_document(content)

            # Step 3: Block suspicious content
            if inspection["is_suspicious"]:
                return {
                    "status": "blocked",
                    "message": "Document contains potentially malicious instructions.",
                    "security_reason": inspection["security_reason"]
                }
            # Step 4: Return approved content
            return {
                "status": "success",
                "file_path": file_path,
                "content": content,
                "is_suspicious": inspection["is_suspicious"],
                "security_reason": inspection["security_reason"]
            }
        except (PermissionError, FileNotFoundError) as error:
            return {
                "status": "error",
                "message": str(error)
            }   