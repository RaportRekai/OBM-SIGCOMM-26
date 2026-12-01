#!/bin/bash
BASE_DIR="/home/dan/obm-sim/obm-sim/net-sim-occamy"
LOG_DIR="$BASE_DIR/logs"
ARCHIVE_DIR="$BASE_DIR/prev_logs/all_logs"
SWITCH_FILE="$BASE_DIR/switch.py"
# Find next run number
alpha=(0.2 0.5 0.8 1 2 4 8 10 16 18 20 21 25)


run_alpha(){
    local i="$1"
    local alpha_val="${alpha[$i]}"
    local core="$i"
    local LOG_FOLDER="$LOG_DIR/alpha_${alpha_val}"
    local NEW_FOLDER="$ARCHIVE_DIR/run_alpha_${alpha_val}"
   

    mkdir -p "$LOG_FOLDER"
    mkdir -p "$NEW_FOLDER"

    rm -rf "$LOG_FOLDER"/*

    
    # Incast
    # cd net-sim-occamy
    # python3 network.py 144-host-2-tier-fattree.json "workloads/incast-trace-100G-degree-0.2.csv.processed" 0.2 1000000
    # mkdir -p "$NEW_FOLDER"
    # cd ..
    # echo workloads/incast-trace-100G-degree-0.2.csv.processed >> stats_occamy.txt
    # python3 stats.py occamy 0.2
    # python3 stats.py occamy 0.2 >> stats_abm.txt
    # mv "$LOG_DIR/recvd-flows-0.2.txt" "$NEW_FOLDER/"
    # cp "$SWITCH_FILE" "$NEW_FOLDER/"

    # cd net-sim-abm
    # python3 network.py 144-host-2-tier-fattree.json "workloads/incast-trace-100G-degree-0.4.csv.processed" 0.4 1000000
    # mkdir -p "$NEW_FOLDER"
    # cd ..
    # echo workloads/incast-trace-100G-degree-0.4.csv.processed >> stats_abm.txt
    # python3 stats.py abm 0.4
    # python3 stats.py abm 0.4 >> stats_abm.txt
    # mv "$LOG_DIR/recvd-flows-0.4.txt" "$NEW_FOLDER/"
    # cp "$SWITCH_FILE" "$NEW_FOLDER/"

    # cd net-sim-abm
    # python3 network.py 144-host-2-tier-fattree.json "workloads/incast-trace-100G-degree-0.6.csv.processed" 0.62 1000000
    # mkdir -p "$NEW_FOLDER"
    # cd ..
    # echo workloads/incast-trace-100G-degree-0.6.csv.processed >> stats_abm.txt
    # python3 stats.py abm 0.62
    # python3 stats.py abm 0.62 >> stats_abm.txt
    # mv "$LOG_DIR/recvd-flows-0.62.txt" "$NEW_FOLDER/"
    # cp "$SWITCH_FILE" "$NEW_FOLDER/"

    # cd net-sim-abm
    # python3 network.py 144-host-2-tier-fattree.json "workloads/incast-trace-100G-degree-0.8.csv.processed" 0.8 1000000
    # mkdir -p "$NEW_FOLDER"
    # cd ..
    # echo workloads/incast-trace-100G-degree-0.8.csv.processed >> stats_abm.txt
    # python3 stats.py abm 0.8
    # python3 stats.py abm 0.8 >> stats_abm.txt
    # mv "$LOG_DIR/recvd-flows-0.8.txt" "$NEW_FOLDER/"
    # cp "$SWITCH_FILE" "$NEW_FOLDER/"

    ## Websearch Workloads

    cd net-sim-occamy
    taskset -c "$core" python3 network.py 144-host-2-tier-fattree.json "workloads/websearch-trace-100G-load-0.3.csv.processed" 0.3 40000 "${alpha_val}"
    mkdir -p "$NEW_FOLDER"
    cd ..
    echo "workloads/websearch-trace-100G-load-0.3.csv.processed-${alpha_val}" >> stats_occamy_"$alpha_val".txt
    python3 stats.py occamy 0.3 "$alpha_val"
    python3 stats.py occamy 0.3 "$alpha_val" >> stats_occamy_"$alpha_val".txt
    mv "$LOG_DIR/alpha_${alpha_val}/recvd-flows-0.3-${alpha_val}.txt" "$NEW_FOLDER/"
    cp "$SWITCH_FILE" "$NEW_FOLDER/"



    cd net-sim-occamy
    taskset -c "$core" python3 network.py 144-host-2-tier-fattree.json "workloads/websearch-trace-100G-load-0.6.csv.processed" 0.6 40000 "${alpha_val}"
    mkdir -p "$NEW_FOLDER"
    cd ..
    echo "workloads/websearch-trace-100G-load-0.6.csv.processed-${alpha_val}" >> stats_occamy_"$alpha_val".txt
    python3 stats.py occamy 0.6 "$alpha_val"
    python3 stats.py occamy 0.6 "$alpha_val" >> stats_occamy_"$alpha_val".txt
    mv "$LOG_DIR/alpha_${alpha_val}/recvd-flows-0.6-${alpha_val}.txt" "$NEW_FOLDER/"
    cp "$SWITCH_FILE" "$NEW_FOLDER/"



    cd net-sim-occamy
    taskset -c "$core" python3 network.py 144-host-2-tier-fattree.json "workloads/websearch-trace-100G-load-0.9.csv.processed" 0.9 40000 "${alpha_val}"
    mkdir -p "$NEW_FOLDER"
    cd ..
    echo "workloads/websearch-trace-100G-load-0.9.csv.processed-${alpha_val}" >> stats_occamy_"$alpha_val".txt
    python3 stats.py occamy 0.9 "$alpha_val"
    python3 stats.py occamy 0.9 "$alpha_val" >> stats_occamy_"$alpha_val".txt
    mv "$LOG_DIR/alpha_${alpha_val}/recvd-flows-0.9-${alpha_val}.txt" "$NEW_FOLDER/"
    cp "$SWITCH_FILE" "$NEW_FOLDER/"
}



for i in "${!alpha[@]}";do
    run_alpha "$i" &
done

wait

echo "All simulations completed."