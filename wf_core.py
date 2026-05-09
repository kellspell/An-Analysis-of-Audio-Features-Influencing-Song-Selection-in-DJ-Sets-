"""
wf_core.py
----------
Orchestrates the full exploratory data analysis workflow:
  Step 1 — wf_dataprocessing: cleans raw data from data_original/
  Step 2 — wf_visualization:  generates statistics and visuals

"""

import wf_dataprocessing
import wf_visualization


def main():
    print("=" * 50)
    print("Step 1: Data Processing")
    print("=" * 50)
    wf_dataprocessing.main()

    print()
    print("=" * 50)
    print("Step 2: Visualization & Statistics")
    print("=" * 50)
    wf_visualization.main()

    print()
    print("Workflow complete.")


if __name__ == "__main__":
    main()
