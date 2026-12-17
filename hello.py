import sys
from datetime import datetime

if len(sys.argv) < 2:
    print(f"Usage: python3 {sys.argv[0]} <name>")
    sys.exit(1)

current_time = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
print(f"Hello {sys.argv[1]}, right now the time is {current_time}")
