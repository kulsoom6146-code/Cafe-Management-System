from groq import Groq
import os

class CafeAI:
    def __init__(self, api_key=None, model=None):
        # Prefer API key from argument, fallback to environment variable
        self.api_key = api_key or os.environ.get("GROQ_API_KEY")
        if not self.api_key:
            self.client = None
        else:
            self.client = Groq(api_key=self.api_key)
        # Use a supported Groq model; can be overridden with GROQ_MODEL.
        # Common supported chat models include:
        #   compound-beta, compound-beta-mini, gemma2-9b-it,
        #   llama-3.1-8b-instant, llama-3.3-70b-versatile,
        #   meta-llama/llama-4-maverick-17b-128e-instruct,
        #   meta-llama/llama-4-scout-17b-16e-instruct,
        #   meta-llama/llama-guard-4-12b,
        #   moonshotai/kimi-k2-instruct, openai/gpt-oss-120b,
        #   openai/gpt-oss-20b, qwen/qwen3-32b
        self.model = model or os.environ.get("GROQ_MODEL", "llama-3.1-8b-instant")

    def ask_assistant(self, user_query, menu_data):
        if not self.client:
            return "AI Error: Groq API Key not found. Please set your API key."

        # Create a system prompt so the AI knows its role and the menu
        system_prompt = f"""
        You are the AI Assistant for 'Crystal Bite Cafe'. 
        Here is our current Menu Data (Categories and Items): {menu_data}
        
        Instructions:
        1. Only suggest items from the menu provided.
        2. Be polite, concise, and helpful.
        3. If a user asks for a recommendation, suggest a popular combo or a deal.
        4. Focus on helping the user make a decision based on their budget or preferences.
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_query},
                ],
                model=self.model,
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            return f"AI Error: {str(e)}"
