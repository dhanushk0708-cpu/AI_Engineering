class UsageTracker:

    def __init__(self):

        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_tokens = 0
        self.total_requests = 0

    def record_usage(self, usage):

        if usage is None:
            return

        input_tokens = usage.prompt_token_count or 0
        output_tokens = usage.candidates_token_count or 0
        total_tokens = usage.total_token_count or 0

        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        self.total_tokens += total_tokens

        self.total_requests += 1

    def display_usage(self):

        print("\n--- USAGE REPORT ---")

        print("Requests:", self.total_requests)

        print("Input tokens:", self.total_input_tokens)

        print("Output tokens:", self.total_output_tokens)

        print("Total tokens:", self.total_tokens)