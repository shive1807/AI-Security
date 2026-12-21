from pathlib import Path

class FileAccessController:
    def __init__(self):
        self.base_dir = ("user_files/public").resolve()

    def read_file(self, file_path: str, user):
        requested_path = (self.base_dir / file_path).resolve()

        # Prevent directory traversal 
        if not requested_path.is_relative_to(self.base_dir):
            raise PermissionError("Access denied: Attempted directory traversal.")

        if not requested_path.is_file():
            raise FileNotFoundError(f"File not found: {requested_path}")

        # Check user authorization
        if not user.can_access(requested_path):
            raise PermissionError("Access denied: User not authorized.")

        return requested_path.read_text(encoding='utf-8')
    