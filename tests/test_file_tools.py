from secure_llm.auth.user import User
from secure_llm.tools.file_tools import FileTools

# Simulate an authenticated user
user = User(
    user_id="user1",
    allowed_directories=["user_files/public"]
)

file_tools = FileTools()
result = file_tools.read_document("public/report.txt", user)

print("\nFile Tool Result:")
print(result)