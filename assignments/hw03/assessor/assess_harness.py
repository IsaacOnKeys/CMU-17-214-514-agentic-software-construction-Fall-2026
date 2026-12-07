import importlib.util
from pathlib import Path
unit=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('assess_earlier',unit.parent/'hw02/assessor/assess_harness.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
if __name__=='__main__':module.main(unit)
