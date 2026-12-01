#!/bin/bash

set -e

# Navigate to the repository root
cd "$(dirname "$0")"

# Create the virtual environment if it does not exist
if [ ! -f obm/bin/activate ]; then
    echo "Python virtual environment not found."
    echo "Creating virtual environment..."
    bash create_virtual_env.sh
else
    echo "Existing Python virtual environment found."
fi

# Activate the virtual environment
source obm/bin/activate

echo "Starting Figure 2 - Workload A"
(cd fig-2/workload-A && bash bash_script.sh)

echo "Starting Figure 2 - Workload B"
(cd fig-2/workload-B && bash run.sh)

echo "Starting Figure 3"
(cd fig-3 && bash run.sh)

echo "Starting Figure 11"
(cd fig-11 && bash run.sh)

echo "Starting Figure 12"
(cd fig-12 && bash run.sh)

echo "Starting Figure 13"
(cd fig-13 && bash run.sh)

echo "Starting Figure 14"
(cd fig-14 && bash run.sh)

echo "Starting Figure 15"
(cd fig-15 && bash run.sh)

echo "Starting Figure 16"
(cd fig-16 && bash run.sh)

echo "Starting Figure 17"
(cd fig-17 && bash run.sh)

echo "Starting Figure 18"
(cd fig-18 && bash run.sh)

echo "Starting Figure 19"
(cd fig-19 && bash run.sh)

echo "Starting Figure 20"
(cd fig-20/delay_exp && bash bash_seq.sh)

echo "Starting Figure 21"
(cd fig-21/page_exp && bash bash_seq.sh)

echo "All simulation experiments completed."