"""Assessor-only keyed service wrapper; fault plan and database stay private."""
import importlib.util
from pathlib import Path
path = Path(__file__).resolve().parents[2] / 'hw05/notifier/service.py'
spec = importlib.util.spec_from_file_location('notification_simulator', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
if __name__ == '__main__':
    module.main(operating=True)
