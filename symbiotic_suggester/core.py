import openai
import os

class SymbioticSuggester:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY environment variable or pass it directly.")
        openai.api_key = self.api_key

    def suggest_alternatives(self, code_snippet: str, language: str = "python", style_preference: str = "idiomatic") -> str:
        prompt = f"""
        Analyze the following {language} code snippet and suggest a more idiomatic or Pythonic alternative. 
        Focus on clarity, conciseness, and common practices for {language}.
        If the style preference is '{style_preference}', prioritize that.
        
        Original Code:
        ```
        {code_snippet}
        ```
        
        Alternative Code:
        """
        
        try:
            response = openai.Completion.create(
                engine="text-davinci-003",
                prompt=prompt,
                max_tokens=200,
                n=1,
                stop=None,
                temperature=0.7,
            )
            suggestion = response.choices[0].text.strip()
            return suggestion
        except Exception as e:
            return f"Error generating suggestion: {e}"
