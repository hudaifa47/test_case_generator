from config import ModelConfigurator
from modules import CoTModule

def main():
    # Configure the model
    config = ModelConfigurator()
    config.configure()
    
    # config = ModelConfigurator(
    #     model_name="depe8k0q5ss9dm2",
    #     token="flp_anPgthTInq0UFnSdXCthUgt8wGZ1YTpGasLFf72MA6i93"
    # )
    # config.configure()

    # Run a sample requirement conversion
    cot = CoTModule()
    requirement = "When LigSignal_36 > 26, the ECU shall trigger an alert."
    signal_info = {
        "LigSignal_36": {
            "type": "Integer",
            "unit": "km",
            "min_value": 6.65,
            "max_value": 15.81
        }
    }
    requirement_function = cot.generate_function(requirement)
    print(requirement_function.x_spec)
    test_case = cot.generate_test_case(requirement_function.x_spec, signal_info)
    print(test_case.test_case)

if __name__ == "__main__":
    main()






# from config.model_config import ModelConfigurator
# from modules import CoTModule

# def main():
#     ModelConfigurator(
#         model_name="meta-llama/Meta-Llama-3-70B-Instruct",
#         hf_token="your_hf_token_here"
#     ).configure()

#     requirement = "The BatterySOH should be the minimum of BatterySOH_1 and BatterySOH_2."
#     cot = CoTModule()
#     requirement_function = cot.generate_function(requirement)

#     print("Generated Function:\n", requirement_function)

#     test_case_code = cot.generate_test_case(requirement_func=requirement_function)

#     print("\nGenerated Test Cases:\n", test_case_code)

# if __name__ == '__main__':
#     main()