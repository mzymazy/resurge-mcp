"""Run conformance tests without pytest, using unittest discovery."""
import sys, unittest
from pathlib import Path
root=Path(__file__).parents[1]
sys.path.insert(0,str(root/'packages'))
suite=unittest.TestLoader().discover(str(root/'tests'), pattern='test_*.py')
result=unittest.TextTestRunner(verbosity=1).run(suite)
print(f'tests_run={result.testsRun} failures={len(result.failures)} errors={len(result.errors)}')
sys.exit(0 if result.wasSuccessful() else 1)
