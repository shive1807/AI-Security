
from concurrent.futures import ThreadPoolExecutor, TimeoutError


class ToolExecutor:

    def __init__(self, timeout_seconds=10):
        self.timeout_seconds = timeout_seconds
        self.executor = ThreadPoolExecutor(max_workers=3)

    def execute(self, function, *args, **kwargs):

        future = self.executor.submit(
            function,
            *args,
            **kwargs
        )

        try:
            return future.result(timeout=self.timeout_seconds)

        except TimeoutError:
            future.cancel()

            return {
                "status": "error",
                "message": "Tool execution timed out."
            }
