from secure_llm.auth.user import User
from secure_llm.files.access import FileAccessController

user = User(
    user_id="user1",
    allowed_directories=["user_files/public"]
)

file_controller = FileAccessController()

try:
    content = file_controller.read_file("../private/secret.txt", user)
    print("File content:")
    print(content)
except (PermissionError, FileNotFoundError) as error:
    print(f"Security error: {error}")