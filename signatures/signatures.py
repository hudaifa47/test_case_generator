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



class TestCaseGeneratorSignature(dspy.Signature):
    """
    Given:
    - A Python function (as a string) implementing logic on input signals
    - (Optional) A dictionary of input signal values and expected output

    Generate:
    - A complete Python script that includes:
        1. The exact function definition (verbatim, unmodified)
        2. A `unittest.TestCase` class with at least 3 test methods:
            - Covering realistic input cases
            - Using `assertEqual(...)` for value checks or `assertTrue/False(...)` for boolean returns
        3. `if __name__ == "__main__": unittest.main()` block

    Requirements:
    - Use **exact signal names** (case-sensitive) as in the function
    - Use the function name **as-is** in the tests
    - If `signal_dict` is provided, base test values and expected outputs on it
    - If `signal_dict` is not provided, generate appropriate example test values and expected results
    - Avoid using external libraries (like NumPy, pandas, etc.)
    - Ensure test cases are meaningful: include one normal case, one edge/boundary case, and one unexpected/extreme case
    - Output must be a complete and executable Python script
    """
    
    function_code: str = dspy.InputField(desc="The Python function implementing requirement logic")
    signal_dict: str = dspy.InputField(desc="Dictionary of input signal values and expected outputs", default=None)
    test_case: str = dspy.OutputField(desc="A full Python script with the function and unittest test cases")