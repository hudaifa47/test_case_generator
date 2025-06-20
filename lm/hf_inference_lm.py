# import os
# import dspy
# from huggingface_hub import InferenceClient
# from dotenv import load_dotenv

# class HuggingFaceInferenceLM(dspy.LM):
#     def __init__(self, model_name="meta-llama/Llama-3.3-70B-Instruct", hf_token=None):
#         load_dotenv()
#         hf_token = hf_token or os.getenv("HF_TOKEN")
#         assert hf_token, "HF_TOKEN not set in environment or passed explicitly."

#         self.model_name = model_name
#         self.client = InferenceClient(provider="sambanova", api_key=hf_token)
#         super().__init__(model_name)

#     def __call__(self, prompt=None, messages=None, **kwargs):
#         if messages:
#             prompt = self._format_messages(messages)
#         elif not prompt:
#             raise ValueError("Must provide either 'prompt' or 'messages'.")

#         structured_prompt = f"""
# {prompt}

# Please format your response as:
# reasoning: <your reasoning here>
# x_spec: <your final Python function or output>
# """

#         response = self.client.chat.completions.create(
#             model=self.model_name,
#             messages=[{"role": "user", "content": structured_prompt}],
#             max_tokens=kwargs.get("max_new_tokens", 512),
#             temperature=kwargs.get("temperature", 0.7),
#             top_p=kwargs.get("top_p", 0.9)
#         )

#         output = response.choices[0].message.content.strip()
#         if not output:
#             raise RuntimeError("LLM returned empty output.")
#         return output

#     def _format_messages(self, messages):
#         return "\n".join(f"{m['role']}: {m['content']}" for m in messages)