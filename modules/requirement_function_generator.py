# import dspy
# from signatures import RequirementFunctionSignature

# class CoTModule:
#     def __init__(self):
#         self.chain = dspy.ChainOfThought(RequirementFunctionSignature)

#     def generate_function(self, requirement_desc: str, signal_attributes: dict = None):
#         return self.chain(requirement_desc=requirement_desc)
    



# import dspy
# from signatures import RequirementFunctionSignature, TestCaseGeneratorSignature, ScriptifyTestSuiteSignature

# class CoTModule:
#     def __init__(self):
#         self.requirement_function_chain = dspy.ChainOfThought(RequirementFunctionSignature)
#         self.test_case_chain = dspy.ChainOfThought(TestCaseGeneratorSignature)
#         self.scriptify_chain = dspy.ChainOfThought(ScriptifyTestSuiteSignature)

#     def generate_function(self, requirement_desc: str):
#         return self.requirement_function_chain(requirement_desc=requirement_desc)

#     def generate_test_case(
#         self,
#         function_code: str,
#         previous_test_code: str = None,
#         quality_metrics: str = None,
#         feedback_text: str = None
#     ):
#         test_case = self.test_case_chain(
#             function_code=function_code,
#             previous_test_code=previous_test_code,
#             quality_metrics=quality_metrics,
#             feedback_text=feedback_text
#         )
#         # print(test_case)
#         test_script = self.scriptify_chain(function_code=function_code, test_class_code=test_case)
#         return test_script.script


import dspy
from signatures import RequirementFunctionSignature, TestCaseGeneratorSignature, ScriptifyTestSuiteSignature
from config import ModelConfigurator

class CoTModule:
    def __init__(self):
        # Configure Qwen3 model for primary chains
        llama3 = ModelConfigurator(model_name="ollama_chat/qwen3:8b")
        llama3.configure()

        self.requirement_function_chain = dspy.ChainOfThought(RequirementFunctionSignature)
        self.test_case_chain = dspy.ChainOfThought(TestCaseGeneratorSignature)

        # Prepare Starcoder2 config for scriptify stage (lazy init)
        # self.scriptify_model_name = "ollama/dolphin-llama3"

    def generate_function(self, requirement_desc: str):
        return self.requirement_function_chain(requirement_desc=requirement_desc)

    def generate_test_case(
        self,
        function_code: str,
        previous_test_code: str = None,
        quality_metrics: str = None,
        feedback_text: str = None
    ):
        test_case = self.test_case_chain(
            function_code=function_code,
            previous_test_code=previous_test_code,
            quality_metrics=quality_metrics,
            feedback_text=feedback_text
        )

        # # Switch to Starcoder2 only for this final script generation step
        # dolphin_llama3 = ModelConfigurator(model_name=self.scriptify_model_name)
        # dolphin_llama3.configure()

        scriptify_chain = dspy.ChainOfThought(ScriptifyTestSuiteSignature)
        test_script = scriptify_chain(function_code=function_code, test_class_code=test_case.test_case)
        return test_script.script
        # return test_case.test_case
