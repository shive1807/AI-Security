
from pathlib import Path


class FileAccessController:
    def __init__(self):
        self.base_dir = Path("user_files").resolve()

    def read_file(self, file_path: str, user):
        requested_path = (self.base_dir / file_path).resolve()

        if not requested_path.is_relative_to(self.base_dir):
            raise PermissionError("Invalid file path")

        if not requested_path.is_file():
            raise FileNotFoundError("File not found")

        if not user.can_access(requested_path):
            raise PermissionError("Access denied")

        return requested_path.read_text(encoding="utf-8")
