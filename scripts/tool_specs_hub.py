# Appends the Career, Health, Text, Converters and Media tools (one module per category) to SPECS.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'hubtools'))
from tool_specs import SPECS
import career  # noqa: F401  (each module appends to SPECS on import)
for _m in ('health', 'textsocial', 'converters', 'media'):
    if os.path.exists(os.path.join(os.path.dirname(__file__), 'hubtools', _m + '.py')):
        __import__(_m)
