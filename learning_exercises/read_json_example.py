import json
import os
script_dir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(script_dir, "example-case.json"), "r") as file: # 
    case_data = json.load(file)

print(case_data)

print(case_data,"expected", [case["expected"] for case in case_data])   