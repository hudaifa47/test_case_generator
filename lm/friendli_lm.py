# # config/friendli_lm.py

# import os
# import dspy
# from friendli import SyncFriendli
# from dotenv import load_dotenv

# class FriendliLM(dspy.LM):
#     def __init__(self, model: str, token: str = None):
#         load_dotenv()
#         token = token or os.getenv("FRIENDLI_TOKEN")
#         assert token, "Friendli token not provided and not found in environment."
#         self.model = model
#         self.client = SyncFriendli(token=token)
#         super().__init__(model=model)

#     def __call__(self, prompt=None, messages=None, **kwargs) -> str:
#         if messages:
#             prompt = "\n".join(f"{m['role']}: {m['content']}" for m in messages)

#         if prompt is None:
#             raise ValueError("Either 'prompt' or 'messages' must be provided.")

#         response = self.client.complete(
#             model=self.model,
#             prompt=prompt,
#             max_tokens=kwargs.get("max_new_tokens", 512),
#             temperature=kwargs.get("temperature", 0.7),
#             top_p=kwargs.get("top_p", 0.9)
#         )

#         return response.choices[0].text