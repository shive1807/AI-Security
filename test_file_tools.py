from user import User
from file_tools import FileTools

# Simulate an authenticated user
user = User(
    user_id="user1",
    allowed_directories=["user_files/public"]
)

file_tools = FileTools()
result = file_tools.read_document("private/secret.txt", user)

print("\nFile Tool Result:")
print(result)