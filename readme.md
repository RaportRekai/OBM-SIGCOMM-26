# OBM: Optimal Shared Packet Buffer Management in Switches

This repository contains the artifacts for the paper:

**OBM: Optimal Shared Packet Buffer Management in Switches**
ACM SIGCOMM 2026

All experiments are organized within the `all-sim` branch. Each figure has a dedicated directory named `fig-X`, where X corresponds to the figure number in the paper.

The artifact supports two modes of execution:

- **Individual execution:** Reproduce a specific figure by following the instructions in its corresponding directory.
- **Centralized execution:** Execute the simulation experiments sequentially using the `run_all.sh` script provided in the repository root.

Each figure directory contains its own `README.md` with detailed instructions for running the corresponding experiment and generating the results and plots.

---

## 1. Repository Organization

The repository is organized as follows:

```text
OBM-SIGCOMM-26/
├── README.md
├── create_virtual_env.sh
├── run_all.sh
├── fig-2/
├── fig-3/
├── fig-9/
├── fig-10/
├── fig-11/
├── fig-12/
├── fig-13/
├── fig-14/
├── fig-15/
├── fig-16/
├── fig-17/
├── fig-18/
├── fig-19/
├── fig-20/
└── fig-21/
```

Each directory directly corresponds to a figure in the paper. For example, `fig-21/` contains the code and instructions required to reproduce Figure 21.

All experiments are accessible within the `all-sim` branch without switching between branches.

---

## 2. Clone the Repository

Clone the `all-sim` branch of the artifact repository and enter the repository directory:

```bash
git clone -b all-sim https://github.com/RaportRekai/OBM-SIGCOMM-26.git

cd OBM-SIGCOMM-26
```

---

## 3. System Requirements and Expected Runtime

### Software Requirements

- Linux operating system (Ubuntu recommended)
- Python 3.10
- Python virtual environment support
- Tkinter
- `taskset` (provided by the `util-linux` package)
- AMD Xilinx Vivado ML Standard Edition 2022.2 (for FPGA experiments only)

### Recommended Hardware Requirements

- At least 8 available logical CPU cores for parallel simulation execution.
- Sufficient disk space to store generated simulation logs and intermediate results.

The simulation scripts use `taskset` to assign individual simulation processes to specific logical CPUs.

Users running the experiments on machines with fewer available CPUs should modify the CPU affinity assignments in the execution scripts or execute the simulations sequentially.

### Expected Runtime

Individual simulation experiments may take approximately **3–4 hours** to complete on a machine with the recommended CPU resources.

Running the complete set of simulation experiments using the centralized execution script may take several tens of hours.

Actual execution times depend on processor performance, workload configuration, and available system resources.

---

## 4. Environment Setup

The common Python virtual environment only needs to be created **once** and can be reused across all experiments.

### Automatic Environment Setup

When using the centralized execution script (`run_all.sh`), the script automatically checks whether the virtual environment exists.

If the environment is not present, it executes `create_virtual_env.sh` to create the environment before running the experiments.

### Manual Environment Setup

Users who wish to execute individual experiments can create the environment by running the following command from the repository root:

```bash
bash create_virtual_env.sh
```

The setup requires the following system dependencies:

```bash
sudo apt update
sudo apt install python3.10-venv python3-tk util-linux
```

The environment setup creates a Python virtual environment named `obm` in the repository root and installs the required Python dependencies:

```text
numpy
matplotlib
pandas
joblib
scikit-learn
```

After setup, activate the environment:

```bash
source obm/bin/activate
```

You should see `(obm)` in your terminal prompt.

> **Important:** Do not recreate the virtual environment for every experiment. The same environment can be reused across all figure directories.

The initial environment setup may require `sudo` privileges to install system dependencies.

---

## 5. Centralized Execution of Simulation Experiments

A centralized execution script, `run_all.sh`, is provided in the repository root to simplify the reproduction of the simulation experiments.

From the repository root, execute:

```bash
bash run_all.sh
```

The script automatically:

1. Checks whether the `obm` Python virtual environment exists.
2. Executes `create_virtual_env.sh` if the environment is not present.
3. Activates the virtual environment.
4. Navigates to the appropriate experiment directories.
5. Executes the simulation experiments sequentially.
6. Displays progress information indicating which experiment is currently being executed.

The centralized script executes the experiments corresponding to:

```text
Figure 2  (Workload A and Workload B)
Figure 3
Figure 11
Figure 12
Figure 13
Figure 14
Figure 15
Figure 16
Figure 17
Figure 18
Figure 19
Figure 20
Figure 21
```

Although the centralized script executes the figure experiments sequentially, individual experiments may execute multiple buffer management algorithms in parallel to reduce execution time.

Figures 9 and 10 are not included in the centralized execution script and should be reproduced separately by following the instructions in their respective directories.

> **Note:** Running the centralized script is optional. Users interested in reproducing specific figures can execute the corresponding experiments independently, as described in the following section.

---

## 6. Individual Experiment Execution

Each experiment can be executed independently without running the centralized script.

We recommend evaluating individual figures in the following order:

```text
Figure 21
Figure 20
Figure 19
Figure 18
Figure 17
Figure 16
Figure 15
Figure 13
Figure 12
Figure 11
Figure 14
Figure 2
Figure 3
Figure 9
Figure 10
```

This is the recommended artifact-evaluation order rather than numerical figure order.

For each figure:

1. Activate the Python virtual environment.
2. Navigate to the corresponding experiment directory.
3. Read the `README.md` in that directory.
4. Follow the instructions to execute the experiment and generate the corresponding plot.
5. Compare the generated results with the corresponding figure in the paper.

Pre-generated figures are not included in the simulation experiment directories. Users should generate the figures using the results obtained from their own simulation runs.

### Example: Reproducing Figure 21

From the repository root, activate the Python environment:

```bash
source obm/bin/activate
```

Navigate to the Figure 21 directory:

```bash
cd fig-21
```

Read the experiment-specific instructions:

```bash
cat README.md
```

Follow the instructions provided in the README to execute the experiment and reproduce Figure 21.

After completing Figure 21, navigate to Figure 20:

```bash
cd ../fig-20
cat README.md
```

Continue in the same manner for the remaining figures.

The Python virtual environment remains active while navigating between experiment directories.

---

## 7. Mapping Directories to Paper Experiments

| Directory   | Paper Figure | Experiment                                                              |
| ----------- | ------------ | ----------------------------------------------------------------------- |
| `fig-2/`  | Figure 2     | DT throughput versus alpha                                              |
| `fig-3/`  | Figure 3     | Single versus multiple priority-class behavior                          |
| `fig-9/`  | Figure 9     | Switch throughput under different traffic distributions and burst sizes |
| `fig-10/` | Figure 10    | FPGA resource utilization and clock-speed scaling                       |
| `fig-11/` | Figure 11    | Incast / DCTCP — single priority class                                 |
| `fig-12/` | Figure 12    | Incast / SWIFT — single priority class                                 |
| `fig-13/` | Figure 13    | Websearch / DCTCP — single priority class                              |
| `fig-14/` | Figure 14    | Websearch / SWIFT — single priority class                              |
| `fig-15/` | Figure 15    | Incast / DCTCP — three priority classes                                |
| `fig-16/` | Figure 16    | Incast / SWIFT — three priority classes                                |
| `fig-17/` | Figure 17    | Websearch / DCTCP — three priority classes                             |
| `fig-18/` | Figure 18    | Websearch / SWIFT — three priority classes                             |
| `fig-19/` | Figure 19    | Priority-first versus fairness-first push-out behavior                  |
| `fig-20/` | Figure 20    | Priority-inversion stress test                                          |
| `fig-21/` | Figure 21    | Packet-corruption stress test                                           |

Detailed commands, dependencies, expected outputs, and plotting instructions are provided in the `README.md` of each corresponding experiment directory.

### Single- and Multiple-Priority-Class Experiments

In the single-priority-class experiments, the switch does not use packet priority information to determine the scheduling order, even if priority values are assigned to packets by the traffic generation code.

In contrast, the multiple-priority-class experiments employ strict-priority scheduling, where priority-1 packets are served before priority-2 packets, and priority-2 packets are served before priority-3 packets.

In particular, Figures 12 and 14 are single-priority-class experiments. The presence of priority assignments in their traffic generation code does not result in priority-based scheduling at the switch.

---

## 8. Hardware Experiments

Some experiments contain FPGA/Vivado components and therefore cannot be reproduced using the Python environment alone.

For these experiments, follow the experiment-specific `README.md` carefully. These README files identify the required Vivado projects, scripts, and any steps that must be run manually.

### Vivado Dependency

- **Software:** AMD Xilinx Vivado ML Standard Edition
- **Version:** 2022.2
- **Target FPGA:** Xilinx Alveo U200 (AU200)
- **Device support:** Alveo
- **Cost:** Free
- **License requirement:** None
- **Account requirement:** A free AMD account is required to download the installer.

### Installation Instructions

1. Visit the [official Vivado 2022.2 download page](https://www.amd.com/en/support/downloads/adaptive-socs-and-fpgas/development-tools/2022-2.html).
2. Download the Vivado ML 2022.2 installer for your operating system.
3. Sign in using your AMD account or create a free account.
4. Select **Vivado ML Standard Edition** when prompted to choose the software edition.
5. Under device selection, enable **Alveo** device support for the Xilinx Alveo U200 (AU200).
6. Complete the installation.
7. Verify the installation by running:

```bash
vivado -version
```

No paid license, evaluation license, or license activation is required for the Standard Edition. A free AMD account is required to download the software.

For further information, refer to the [official Vivado 2022.2 device support and licensing documentation](https://docs.amd.com/r/2022.2-English/ug973-vivado-release-notes-install-license/Supported-Devices).

Vivado is not required for experiments that rely exclusively on software simulation.

---

## 9. Troubleshooting

### Python Virtual Environment Is Missing

From the repository root, run:

```bash
bash create_virtual_env.sh
```

Alternatively, running the centralized execution script automatically creates the virtual environment if it is missing.

### Python Environment Is Not Active

From the repository root, run:

```bash
source obm/bin/activate
```

If you are already inside a figure directory, run:

```bash
source ../obm/bin/activate
```

You should then see `(obm)` in the terminal prompt.

### Tkinter Is Missing

Install the required system package:

```bash
sudo apt install python3-tk
```

Verify the installation from the activated Python environment:

```bash
python -c "import tkinter; print('Tkinter is available')"
```

### CPU Affinity Errors

Some simulation scripts use `taskset` to assign processes to specific logical CPUs.

Check the number of available logical CPUs:

```bash
nproc
```

Check the CPU affinity available to the current shell:

```bash
taskset -pc $$
```

Some execution scripts assume that logical CPU IDs 0–7 are available.

If the specified CPU IDs are unavailable, modify the CPU affinity assignments in the execution scripts to match your system configuration or execute the simulations sequentially.

### Verify the Current Branch

```bash
git branch --show-current
```

The expected output is:

```text
all-sim
```

### Return to the Repository Root

From any experiment subdirectory, run:

```bash
cd "$(git rev-parse --show-toplevel)"
```

### List All Experiment Directories

From the repository root, run:

```bash
ls -d fig-*/
```

---

## 10. Quick Start Summary

### Execute the Simulation Experiments Using the Centralized Script

```bash
git clone -b all-sim https://github.com/RaportRekai/OBM-SIGCOMM-26.git

cd OBM-SIGCOMM-26

bash run_all.sh
```

The centralized script automatically creates and activates the Python virtual environment if necessary.

### Execute an Individual Experiment

```bash
git clone -b all-sim https://github.com/RaportRekai/OBM-SIGCOMM-26.git

cd OBM-SIGCOMM-26

bash create_virtual_env.sh

source obm/bin/activate

cd fig-21

cat README.md
```

If the virtual environment has already been created, skip the environment creation step.

Please use the `README.md` contained in each experiment directory as the authoritative instructions for reproducing that particular figure.
