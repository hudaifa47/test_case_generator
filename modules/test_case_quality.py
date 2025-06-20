import ast
import tempfile
import runpy
import coverage
from collections import Counter


class TestMetricsAnalyzer:
    def __init__(self):
        pass

    def write_to_tempfile(self, code: str) -> str:
        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".py", mode="w")
        temp.write(code)
        temp.close()
        return temp.name

    def compute_coverage_metrics(self, filepath: str) -> dict:
        cov = coverage.Coverage(branch=True)
        cov.start()
        try:
            runpy.run_path(filepath, run_name="__main__")
        except SystemExit:
            pass  # allow unittest.main() to exit
        cov.stop()
        cov.save()
        analysis = cov.analysis2(filepath)
        summary = cov._analyze(filepath)

        total_lines = len(analysis[1])
        missed_lines = len(analysis[3])
        executed_lines = total_lines - missed_lines
        line_coverage = 100 * executed_lines / total_lines if total_lines else 0

        branch_data = summary.branch_stats()
        total_branches = sum(pair[0] for pair in branch_data.values())
        covered_branches = sum(pair[1] for pair in branch_data.values())
        branch_coverage = 100 * covered_branches / total_branches if total_branches else 100.0

        return {
            "line_coverage": round(line_coverage, 2),
            "branch_coverage": round(branch_coverage, 2)
        }

    def compute_ast_metrics(self, code: str) -> dict:
        tree = ast.parse(code)

        test_func_count = 0
        total_asserts = 0
        assert_types = Counter()
        assert_raises_tests = 0

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
                test_func_count += 1
                has_raises = False
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Attribute):
                        if sub.func.attr.startswith("assert"):
                            total_asserts += 1
                            assert_types[sub.func.attr] += 1
                            if sub.func.attr == "assertRaises":
                                has_raises = True
                if has_raises:
                    assert_raises_tests += 1

        avg_asserts_per_test = round(total_asserts / test_func_count, 2) if test_func_count else 0
        assert_diversity = len(assert_types)
        percent_assert_raises = round(100 * assert_raises_tests / test_func_count, 2) if test_func_count else 0

        return {
            "total_test_cases": test_func_count,
            "avg_asserts_per_test": avg_asserts_per_test,
            "assertion_type_diversity": assert_diversity,
            "percent_tests_using_assertRaises": percent_assert_raises
        }

    def analyze(self, code: str) -> dict:
        filepath = self.write_to_tempfile(code)
        coverage_metrics = self.compute_coverage_metrics(filepath)
        ast_metrics = self.compute_ast_metrics(code)
        return {**coverage_metrics, **ast_metrics}





################################################################################################################################


# import ast
# import tempfile
# import runpy
# import coverage


# class TestCaseQualityAnalyzer:
#     def __init__(self):
#         pass

#     def write_test_case_to_file(self, code: str) -> str:
#         temp = tempfile.NamedTemporaryFile(delete=False, suffix=".py", mode="w")
#         temp.write(code)
#         temp.close()
#         return temp.name

#     def run_coverage(self, filepath: str) -> dict:
#         cov = coverage.Coverage(branch=True)
#         cov.start()
#         try:
#             runpy.run_path(filepath, run_name="__main__")
#         except SystemExit:
#             pass  # Allow unittest.main() to call sys.exit
#         cov.stop()
#         cov.save()
#         analysis = cov.analysis2(filepath)
#         summary = cov._analyze(filepath)

#         total_lines = len(analysis[1])
#         missed_lines = len(analysis[3])
#         executed_lines = total_lines - missed_lines
#         line_coverage = 100 * executed_lines / total_lines if total_lines else 0

#         # branches = summary.branch_stats()
#         # total_branches = branches["num_branches"]
#         # missing_branches = branches["missing_branches"]
#         # branch_coverage = 100 * (total_branches - missing_branches) / total_branches if total_branches else 100.0


#         branches = summary.branch_stats()

#         total_branches = sum(pair[0] for pair in branches.values())
#         covered_branches = sum(pair[1] for pair in branches.values())

#         branch_coverage = 100 * covered_branches / total_branches if total_branches else 100.0


#         return {
#             "line_coverage": round(line_coverage, 2),
#             "branch_coverage": round(branch_coverage, 2),
#             "missing_lines": analysis[3],
#         }

#     def extract_test_cases_and_constants(self, code: str) -> dict:
#         tree = ast.parse(code)
#         test_constants = []

#         for node in ast.walk(tree):
#             if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
#                 if node.func.attr.startswith("assert"):
#                     for arg in node.args:
#                         if isinstance(arg, ast.Call) and isinstance(arg.func, ast.Name):
#                             test_constants.extend(
#                                 c.value for c in ast.walk(arg)
#                                 if isinstance(c, ast.Constant) and isinstance(c.value, (int, float))
#                             )
#         return {
#             "test_values": sorted(set(test_constants))
#         }

#     def analyze(self, code: str) -> dict:
#         filepath = self.write_test_case_to_file(code)
#         coverage_result = self.run_coverage(filepath)
#         value_info = self.extract_test_cases_and_constants(code)

#         edge_case_coverage = any(v in (0, 1, -1, 100, 999) for v in value_info["test_values"])
#         edge_case_score = 100.0 if edge_case_coverage else 0.0

#         return {
#             **coverage_result,
#             "edge_case_coverage": edge_case_score,
#             "test_values": value_info["test_values"]
#         }



####################################################################################################


# import ast
# import tempfile
# import runpy
# import coverage


# def write_test_case_to_file(code: str) -> str:
#     temp = tempfile.NamedTemporaryFile(delete=False, suffix=".py", mode="w")
#     temp.write(code)
#     temp.close()
#     return temp.name


# def run_coverage(filepath: str) -> dict:
#     cov = coverage.Coverage(branch=True)
#     cov.start()
#     try:
#         runpy.run_path(filepath, run_name="__main__")
#     except SystemExit:
#         pass
#     cov.stop()
#     cov.save()
#     analysis = cov.analysis2(filepath)
#     summary = cov._analyze(filepath)

#     total_lines = len(analysis[1])
#     missed_lines = len(analysis[3])
#     executed_lines = total_lines - missed_lines
#     line_coverage = 100 * executed_lines / total_lines if total_lines else 0

#     branches = summary.branch_stats()
#     total_branches = branches["num_branches"]
#     missing_branches = branches["missing_branches"]
#     branch_coverage = 100 * (total_branches - missing_branches) / total_branches if total_branches else 100.0

#     return {
#         "line_coverage": round(line_coverage, 2),
#         "branch_coverage": round(branch_coverage, 2),
#         "missing_lines": analysis[3],
#     }


# def extract_test_cases_and_constants(code: str) -> dict:
#     tree = ast.parse(code)
#     test_constants = []

#     for node in ast.walk(tree):
#         if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
#             if node.func.attr.startswith("assert"):
#                 for arg in node.args:
#                     if isinstance(arg, ast.Call) and isinstance(arg.func, ast.Name):
#                         test_constants.extend(
#                             c.value for c in ast.walk(arg) if isinstance(c, ast.Constant) and isinstance(c.value, (int, float))
#                         )
#     return {
#         "test_values": sorted(set(test_constants))
#     }


# def analyze_test_case_quality(code: str) -> dict:
#     filepath = write_test_case_to_file(code)
#     coverage_result = run_coverage(filepath)
#     value_info = extract_test_cases_and_constants(code)

#     edge_case_coverage = any(v in (0, 1, -1, 100, 999) for v in value_info["test_values"])
#     edge_case_score = 100.0 if edge_case_coverage else 0.0

#     return {
#         **coverage_result,
#         "edge_case_coverage": edge_case_score,
#         "test_values": value_info["test_values"]
#     }
