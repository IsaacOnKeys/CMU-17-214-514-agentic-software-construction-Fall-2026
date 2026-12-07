"""Private HW3 control target; reuses only the earlier assessor engine."""
import importlib.util
from pathlib import Path
path = Path(__file__).resolve().parents[2] / 'hw02/assessor/control_server.py'
spec = importlib.util.spec_from_file_location('hw02_control', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
if __name__ == '__main__':
    module.main(version=2)
