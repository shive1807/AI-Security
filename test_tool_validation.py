
from test_llm_tool_call import validate_tool_arguments

test_cases = [
    {"file_path": "public/report.txt"},
    {"file_path": ""},
    {"file_path": "   "},
    {"file_path": None},
    {"file_path": 12345},
    {},
    None
]

for arguments in test_cases:
    result = validate_tool_arguments(arguments)

    print(f"\nInput: {arguments}")
    print(f"Result: {result}")