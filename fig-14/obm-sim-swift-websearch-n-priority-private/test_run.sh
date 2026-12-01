cd net-sim-abm/
echo python3 network.py 144-host-2-tier-fattree.json workloads/incast-trace-100G-degree-0.4.csv.processed 1000000
python3 network.py 144-host-2-tier-fattree.json workloads/incast-trace-100G-degree-0.4.csv.processed 1000000
cd ..
echo workloads/incast-trace-100G-degree-0.4.csv.processed >> stats_abm.txt
python3 stats.py abm
python3 stats.py abm >> stats_abm.txt