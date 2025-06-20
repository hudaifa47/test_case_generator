# import dspy
# import requests

# class OllamaLlama3LM(dspy.LM):
#     def __init__(self, model_name="llama3", base_url="http://localhost:11434"):
#         self.model_name = model_name
#         self.base_url = base_url
#         super().__init__(model_name)

#     def __call__(self, prompt=None, messages=None, **kwargs):
#         if messages:
#             prompt = "\n".join(f"{m['role']}: {m['content']}" for m in messages)
#         elif not prompt:
#             raise ValueError("You must provide either 'prompt' or 'messages'.")

#         payload = {
#             "model": self.model_name,
#             "prompt": prompt,
#             "stream": False,
#             "options": {
#                 "temperature": kwargs.get("temperature", 0.7),
#                 "top_p": kwargs.get("top_p", 0.9),
#                 "num_predict": kwargs.get("max_new_tokens", 512)
#             }
#         }

#         response = requests.post(f"{self.base_url}/api/generate", json=payload)
#         response.raise_for_status()
#         output = response.json().get("response", "").strip()

#         if not output:
#             raise RuntimeError("Ollama returned an empty response.")

#         return output