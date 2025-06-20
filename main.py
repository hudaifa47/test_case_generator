# from config import ModelConfigurator
# from modules import CoTModule, TestMetricsAnalyzer

# def main():
#     # Configure the model
#     config = ModelConfigurator()
#     config.configure()
    
#     cot = CoTModule()
#     requirement = "`AirbagDeployReady = 1` if `SeatbeltStatus = 1` and `ImpactSensor = 1`. If either signal is invalid, then `AirbagDeployReady = -1`."

#     requirement_function = cot.generate_function(requirement)
#     function_code = requirement_function.x_spec
#     print(function_code)
#     test_case = cot.generate_test_case(requirement_function.x_spec)
#     test_case = clean_code_block(test_case)
#     print(test_case)

#     analyzer = TestMetricsAnalyzer()
#     metrics = analyzer.analyze(test_case)
#     print(metrics)
    

#     feedback = "Improve line and branch coverage. Add missing assertRaises and separate test cases for clarity."

#     # Convert metrics dict to structured text
#     metrics_report = "\n".join(f"{k.replace('_', ' ').title()}: {v}" for k, v in metrics.items())

#     # Run the improved test generator
#     updated_test_case = cot.generate_test_case(
#         function_code=requirement_function.x_spec,
#         previous_test_code=test_case,
#         quality_metrics=metrics_report,
#         feedback_text=feedback
#     )

#     print(updated_test_case)

#     updated_metrics = analyzer.analyze(updated_test_case)

#     print(metrics)
#     print(updated_metrics)
    

# if __name__ == "__main__":
#     main()


####################################################################################################################################

# from modules import CoTModule, TestMetricsAnalyzer


# def clean_code_block(code: str) -> str:
#     code = code.strip()
#     if code.startswith("```"):
#         code = code.strip("`")
#         if "python" in code:
#             code = code.split("python", 1)[-1].strip()
#     return code


# def extract_valid_code(script: str) -> str:
#     lines = script.splitlines()
#     cleaned = []

#     for line in lines:
#         # Skip markdown wrappers or junk
#         if line.strip().startswith("```") or line.strip() in ("", "]]", "[["):
#             continue
#         cleaned.append(line)

#     result = "\n".join(cleaned).strip()

#     # Validate final result is valid Python
#     try:
#         compile(result, "<string>", "exec")
#         return result
#     except SyntaxError as e:
#         print("❌ Still invalid Python code after cleaning:")
#         print(result[:300])
#         raise e



# def main():
#     # Step 1: Configure model
#     # chat_config = ModelConfigurator("ollama_chat/qwen3:8b")
#     # chat_config.configure()    

#     cot = CoTModule()
#     requirement = "The headlamp intensity `HeadlampLevel` shall be 0 for `AmbientLight > 1000 lux`, 1 for `300 ≤ AmbientLight ≤ 1000 lux`, and 2 for `AmbientLight < 300 lux`. If `AmbientLight = -1`, then `HeadlampLevel = -1`."

#     # Step 2: Generate function
#     requirement_function = cot.generate_function(requirement)
#     function_code = requirement_function.x_spec
#     print("Generated function:\n", function_code)

#     # Step 3: Generate initial test case
#     test_case = cot.generate_test_case(function_code)
#     test_case = clean_code_block(test_case)
#     test_case = extract_valid_code(test_case)
#     print("Initial test case:\n", test_case)

#     # Step 4: Analyze test case
#     analyzer = TestMetricsAnalyzer()
#     metrics = analyzer.analyze(test_case)
#     print("Initial metrics:", metrics)

#     # Step 5: Prepare feedback
#     feedback = "Improve line and branch coverage. Add missing assertRaises and separate test cases for clarity."
#     metrics_report = "\n".join(f"{k.replace('_', ' ').title()}: {v}" for k, v in metrics.items())

#     # Step 6: Generate improved test case
#     updated_test_case = cot.generate_test_case(
#         function_code=function_code,
#         previous_test_code=test_case,
#         quality_metrics=metrics_report,
#         feedback_text=feedback
#     )
#     updated_test_case = clean_code_block(updated_test_case)
#     updated_test_case = extract_valid_code(updated_test_case)
#     print("Improved test case:\n", updated_test_case)

#     # Step 7: Re-analyze improved test case
#     updated_metrics = analyzer.analyze(updated_test_case)
#     print("Initial metrics:", metrics)
#     print("Updated metrics:", updated_metrics)


# if __name__ == "__main__":
#     main()


##############################################################################################################

import pandas as pd
import csv
from modules import CoTModule, TestMetricsAnalyzer


def clean_code_block(code: str) -> str:
    code = code.strip()
    if code.startswith("```"):
        code = code.strip("`")
        if "python" in code:
            code = code.split("python", 1)[-1].strip()
    return code


def extract_valid_code(script: str) -> str:
    lines = script.splitlines()
    cleaned = []

    for line in lines:
        if line.strip().startswith("```") or line.strip() in ("", "]]", "[["):
            continue
        cleaned.append(line)

    result = "\n".join(cleaned).strip()

    try:
        compile(result, "<string>", "exec")
        return result
    except SyntaxError as e:
        print("❌ Still invalid Python code after cleaning:")
        print(result[:300])
        raise e


def process_requirements(csv_path):
    df = pd.read_csv(csv_path)

    cot = CoTModule()
    analyzer = TestMetricsAnalyzer()

    # Open CSV output file
    with open("qwen3_metrics_report.csv", "w", newline="") as csvfile:
        fieldnames = ["ID", "Line Coverage (Before)", "Line Coverage (After)",
                      "Branch Coverage (Before)", "Branch Coverage (After)",
                      "Total Tests (Before)", "Total Tests (After)",
                      "Avg Assertions/Test (Before)", "Avg Assertions/Test (After)",
                      "Assertion Diversity (Before)", "Assertion Diversity (After)",
                      "% Using assertRaises (Before)", "% Using assertRaises (After)"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for _, row in df.iterrows():
            req_id = row["ID"]
            requirement = row["Description"]

            print(f"\nProcessing Requirement ID: {req_id}")

            try:
                # Generate function from requirement
                requirement_function = cot.generate_function(requirement)
                function_code = requirement_function.x_spec

                # Generate initial test case
                test_case = cot.generate_test_case(function_code)
                test_case = clean_code_block(test_case)
                test_case = extract_valid_code(test_case)

                # Analyze initial metrics
                initial_metrics = analyzer.analyze(test_case)

                # Prepare feedback
                feedback = "Improve line and branch coverage. Add missing assertRaises and separate test cases for clarity."
                metrics_report = "\n".join(f"{k.replace('_', ' ').title()}: {v}" for k, v in initial_metrics.items())

                # Generate improved test case
                updated_test_case = cot.generate_test_case(
                    function_code=function_code,
                    previous_test_code=test_case,
                    quality_metrics=metrics_report,
                    feedback_text=feedback
                )
                updated_test_case = clean_code_block(updated_test_case)
                updated_test_case = extract_valid_code(updated_test_case)

                # Re-analyze
                updated_metrics = analyzer.analyze(updated_test_case)

                # Write to CSV
                writer.writerow({
                    "ID": req_id,
                    "Line Coverage (Before)": initial_metrics.get("line_coverage"),
                    "Line Coverage (After)": updated_metrics.get("line_coverage"),
                    "Branch Coverage (Before)": initial_metrics.get("branch_coverage"),
                    "Branch Coverage (After)": updated_metrics.get("branch_coverage"),
                    "Total Tests (Before)": initial_metrics.get("total_test_cases"),
                    "Total Tests (After)": updated_metrics.get("total_test_cases"),
                    "Avg Assertions/Test (Before)": initial_metrics.get("avg_asserts_per_test"),
                    "Avg Assertions/Test (After)": updated_metrics.get("avg_asserts_per_test"),
                    "Assertion Diversity (Before)": initial_metrics.get("assertion_type_diversity"),
                    "Assertion Diversity (After)": updated_metrics.get("assertion_type_diversity"),
                    "% Using assertRaises (Before)": initial_metrics.get("percent_tests_using_assertRaises"),
                    "% Using assertRaises (After)": updated_metrics.get("percent_tests_using_assertRaises"),
                })

            except Exception as e:
                print(f"⚠️ Error processing ID {req_id}: {e}")


if __name__ == "__main__":
    process_requirements("20_requirements.csv")  # Replace with your actual file path
