import dspy

class RequirementFunctionSignature(dspy.Signature):
    """
    Given a requirement description, generate a fully self-contained Python function that:
    
    1. Uses all signal names **exactly as they appear** in the requirement (case-sensitive, no renaming, no changes).
    2. Treats signal names as strict identifiers — do not modify letter casing, spacing, or punctuation.
    3. Defines the function with only the input signals as arguments and assigns the output signal inside.
    4. Implements all logic clearly using basic Python constructs (no external libraries).
    
    ⚠️ IMPORTANT:
    - Do **not** change 'BatterySOH_1' to 'battery_soh_1' or 'BatterySoh1'. Use exact spellings and casing.
    - Signal names must be copied **verbatim** from the requirement description.
    
    Example (correct casing):
    Input: "BatterySOH = min(BatterySOH_1, BatterySOH_2)"
    ✅ Output:
    def compute_BatterySOH(BatterySOH_1, BatterySOH_2):
        BatterySOH = min(BatterySOH_1, BatterySOH_2)
        return BatterySOH
    """
    
    requirement_desc = dspy.InputField(desc="The requirement description")
    x_spec = dspy.OutputField(desc="The generated Python function with exact signal casing.")



# class TestCaseGeneratorSignature(dspy.Signature):
#     """
#     Given:
#     - A Python function (as a string) implementing logic on input signals

#     Generate:
#     - A complete Python script that includes:
#         1. The exact function's code (verbatim, unmodified)
#         2. A `unittest.TestCase` class with test methods
#         3. `if __name__ == "__main__": unittest.main()` block

#     Requirements:
#     - Use **exact signal names** (case-sensitive) as in the function
#     - Use the function name **as-is** in the tests
#     - Avoid using external libraries (like NumPy, pandas, etc.)
#     - Ensure test cases are meaningful: include one normal case, one edge/boundary case, and one unexpected/extreme case
#     - Output must be a complete and executable Python script

#     """
    
#     function_code: str = dspy.InputField(desc="The Python function implementing requirement logic")
#     test_case: str = dspy.OutputField(desc="A full Python script with the function and unittest test cases")

class TestCaseGeneratorSignature(dspy.Signature): 
    """
    Generate a complete and executable Python test script based on a given function.

    Inputs:
    - function_code (str): A Python function implementing signal-based logic.
    - Optionally:
        - previous_test_code: Prior generated test suite (for iterative improvement)
        - quality_metrics: Metrics report (e.g., coverage stats)
        - feedback_text: Natural language suggestions or analysis

    Output:
    - A full Python script that includes:
        1. The original function_code (verbatim, unmodified)
        2. A unittest.TestCase class for the function_code with improved test methods
        3. A main block: if __name__ == "__main__": unittest.main()

    Requirements:
    - Use exact signal and function names as defined in the input function_code (case-sensitive)
    - Ensure the necessary libraries are imported.
    - Include at least one test each for:
        - A normal/typical case
        - A boundary/edge case
        - An unexpected/extreme input
    - Leverage feedback inputs (if provided) to improve coverage and structure

    🔒 IMPORTANT:
    - You are completely restrained from inserting placeholders, partial copies, or comments in place of the function names, variable values, etc.
    - The function calls inside test case assertions must be compatible with the function_code, and the assertions must work as intended (i.e., no mismatch in argument count, names, or types).   
    """
    function_code: str = dspy.InputField(desc="The Python function implementing requirement logic, denoted as function_code")
    previous_test_code: str = dspy.InputField(desc="Previously generated test code for feedback", optional=True)
    quality_metrics: str = dspy.InputField(desc="Structured test quality metrics report", optional=True)
    feedback_text: str = dspy.InputField(desc="Textual feedback from analysis or reviewer", optional=True)
    # reasoning = dspy.OutputField(prefix="reasoning:")
    test_case: str = dspy.OutputField(desc="A full Python test script starting without the function_code.")


# class ScriptifyTestSuiteSignature(dspy.Signature):
#     """
#     Given:
#     - A Python function
#     - A unittest.TestCase class (excluding the function)

#     Return:
#     - A complete Python script that includes:
#         1. The exact function_code (verbatim and unmodified)
#         2. The unittest test class (with original test logic and values preserved)
#         3. A main block: if __name__ == "__main__": unittest.main()

#     Constraints:
#     - Do NOT modify, remove, or comment out the input function.
#     - Do NOT change the intended values, structure, or assertions in the provided test cases.
#     - Output must be executable as a standalone script using `python script.py`.

#     **Make the necessary changes to the test script syntax so that the test cases are executable**
#     """
    
#     function_code: str = dspy.InputField(desc="A standalone Python function to be tested")
#     test_class_code: str = dspy.InputField(desc="A unittest.TestCase class to test the function")
#     script: str = dspy.OutputField(desc="A complete Python script including the function and test case")


class ScriptifyTestSuiteSignature(dspy.Signature):
    """
    Given:
    - A Python function
    - A unittest.TestCase class (without the function)

    Return:
    - A valid Python test case script containing:
        1. The exact function_code (unmodified)
        2. The test class (logic and assertions preserved)
        3. A main block: if __name__ == "__main__": unittest.main()

    Requirements:
    - Ensure the necessary libraries are imported yo avoid runtime errors.
    - Ensure that the function calls inside test case assertions are compatible with the function_code
    - The function must not be altered, removed, or commented.
    - Test code must preserve the intended behavior and values.
    - Ensure correct argument names, spellings, and types to avoid runtime errors.
    - The script must run directly with: python script.py or coverage script.py
    - Remove markdown, brackets, or non-code artifacts from the output.

    **In essence, make the unittest code executable**
    """

    function_code: str = dspy.InputField(desc="A standalone Python function to be tested")
    test_class_code: str = dspy.InputField(desc="A unittest.TestCase class to test the function")
    # reasoning = dspy.OutputField(prefix="reasoning:")
    script: str = dspy.OutputField(desc="A complete and executable Python test case using unittest library.")
