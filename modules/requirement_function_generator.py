# import dspy
# from signatures import RequirementFunctionSignature

# class CoTModule:
#     def __init__(self):
#         self.chain = dspy.ChainOfThought(RequirementFunctionSignature)

#     def generate_function(self, requirement_desc: str, signal_attributes: dict = None):
#         return self.chain(requirement_desc=requirement_desc)
    



import dspy
from signatures import RequirementFunctionSignature, TestCaseGeneratorSignature

class CoTModule:
    def __init__(self):
        self.requirement_function_chain = dspy.ChainOfThought(RequirementFunctionSignature)
        self.test_case_chain = dspy.ChainOfThought(TestCaseGeneratorSignature)

    def generate_function(self, requirement_desc: str):
        return self.requirement_function_chain(requirement_desc=requirement_desc)
    
    def generate_test_case(self, function_code: str, signal_dict: str):
        return self.test_case_chain(function_code=function_code, signal_dict=signal_dict)


