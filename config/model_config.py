# import dspy
# from lm import HuggingFaceInferenceLM


# class ModelConfigurator:
#     def __init__(self, model_name="meta-llama/Meta-Llama-3-70B", hf_token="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"):
#         self.model_name = model_name
#         # self.api_base = api_base
#         # self.api_key = api_key
#         self.hf_token = hf_token

#     def configure(self):
#         # lm = dspy.LM(
#         #     self.model_name,
#         #     api_base=self.api_base,
#         #     api_key=self.api_key
#         # )
#         # dspy.configure(lm=lm)
#         lm = HuggingFaceInferenceLM(self.model_name, self.hf_token)
#         dspy.configure(lm=lm)


# from hf_lm import HuggingFaceInferenceLM
# import dspy

# class ModelConfigurator:
#     def __init__(self, model_name="meta-llama/Llama-3.3-70B-Instruct", hf_token=None):
#         self.model_name = model_name
#         self.hf_token = hf_token

#     def configure(self):
#         lm = HuggingFaceInferenceLM(model_name=self.model_name, hf_token=self.hf_token)
#         dspy.configure(lm=lm)



# import dspy

# class ModelConfigurator:
#     def __init__(self, model_name="ollama_chat/deepseek-r1", api_base="http://localhost:11434", api_key=""):
#         self.model_name = model_name
#         self.api_base = api_base
#         self.api_key = api_key

#     def configure(self):
#         lm = dspy.LM(
#             self.model_name,
#             api_base=self.api_base,
#             api_key=self.api_key
#         )
#         dspy.configure(lm=lm)
        
# import dspy

# class ModelConfigurator:
#     def __init__(self, model_name="ollama_chat/qwen3:8b", api_base="http://localhost:11434", api_key=""):
#         self.model_name = model_name
#         self.api_base = api_base
#         self.api_key = api_key  # Ollama doesn't require this

#     def configure(self):
#         lm = dspy.LM(
#             model=self.model_name,
#             api_base=self.api_base,
#             api_key=self.api_key
#         )
        # dspy.configure(lm=lm)


import dspy 

class ModelConfigurator:
    def __init__(self, model_name, api_base="http://localhost:11434", api_key=""):
        """
        Initialize the model configurator with any supported Ollama model.
        Example model names:
        - "ollama_chat/qwen3:8b"     (chat-capable)
        - "ollama/starcoder2:7b"     (code-focused)
        """
        self.model_name = model_name
        self.api_base = api_base
        self.api_key = api_key  # Ollama doesn't use it, but DSPy expects the field

    def configure(self):
        lm = dspy.LM(
            model=self.model_name,
            api_base=self.api_base,
            api_key=self.api_key
        )
        dspy.configure(lm=lm)