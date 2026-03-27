import os


class PromptService:

    def __init__(self):
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        self.prompt_dir = os.path.join(base_dir, "prompts")

    def _load_prompt(self, content_type: str) -> str:
        """
        Load prompt template based on content type
        """
        file_map = {
        "blog": "blog_prompt.txt",
        "instagram": "instagram_prompt.txt",
        "caption": "caption_prompt.txt",
        "billboard": "billboard_prompt.txt",
        "calendar": "calendar_prompt.txt" }  # 🔥 NEW

        file_name = file_map.get(content_type)

        if not file_name:
            raise ValueError(f"Invalid content type: {content_type}")

        file_path = os.path.join(self.prompt_dir, file_name)

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def build_prompt(self, content_type: str, context: str, request):
        """
        Inject context + user input into prompt
        """

        template = self._load_prompt(content_type)

        final_prompt = template.format(
            context=context,
            goal=request.goal,
            platform=getattr(request, "platform", ""),
            tone=getattr(request, "tone", "")
        )

        return final_prompt