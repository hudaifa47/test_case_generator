from config import ModelConfigurator
from modules import CoTModule

config = ModelConfigurator()
config.configure()

cot = CoTModule()
req = "The FuelPumpStatus should be ON if FuelLevel > 10 and EngineStatus is ON."
result = cot.generate_function(req)
print(result.x_spec)