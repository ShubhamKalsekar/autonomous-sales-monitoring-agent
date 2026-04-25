import time
from datetime import datetime

from agent import (
    load_data,
    analyze_with_memory,
    take_action
)

CHECK_INTERVAL = 10   # seconds


def run_agent():

    print("Autonomous Agent Started...")

    while True:

        try:
            print("\n----------------------")
            print(
                f"Checking at {datetime.now()}"
            )

            data = load_data()

            result = analyze_with_memory(data)

            print(result)

            take_action(result)

        except Exception as e:
            print(
                "Agent Error:",
                e
            )

        time.sleep(CHECK_INTERVAL)


if __name__=="__main__":
    run_agent()