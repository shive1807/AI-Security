from pathlib import Path    

class User:
    def __init__(self, user_id: str, allowed_directories: list[str]):
        self.user_id = user_id
        self.allowed_directories = [
            Path(directory).resolve() 
            for directory in allowed_directories
        ]

    def can_access(self, file_path: Path) -> bool:
        requested_path = file_path.resolve()

        return any(
            requested_path.is_relative_to(directory)
            for directory in self.allowed_directories
        )
