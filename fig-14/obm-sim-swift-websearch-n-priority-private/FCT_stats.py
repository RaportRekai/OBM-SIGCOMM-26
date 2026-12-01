import sys
import os
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
#python FCT_stats.py 0.3
# ==========================================
# CONFIGURATION
# ==========================================
# Added 'occamy' to the list
alpha = [0.2, 0.5, 0.8, 1, 2, 4, 8, 10, 16, 18, 20, 21, 25]
#ALGOS = ['credence', 'dt', 'abm', 'obm', 'occamy']
ALGOS = ['obm']
XLIM_START = 80
XLIM_END = 100
STEP = 0.2
# ==========================================

def next_token_value(tokens, key_with_colon):
    for i, t in enumerate(tokens[:-1]):
        if t == key_with_colon:
            return tokens[i+1].rstrip(',')
    return None

def read_obm(wkld):
    data_store = {algo: {'short': [], 'long': []} for algo in ALGOS}
    algo_run_no = {'obm':8}
    for algo in ALGOS:
        # Assumes folder naming convention: net-sim-occamy/logs/...
        #path = f'net-sim-{algo}/logs/recvd-flows-{wkld}.txt'
        path = f'net-sim-{algo}/logs/recvd-flows-{wkld}.txt'
        if algo == 'dt':
            path = f'net-sim-{algo}/prev_logs/all_logs/run_alpha_{sys.argv[2]}/recvd-flows-{wkld}-{sys.argv[2]}.txt'
        if algo == 'abm':
            path = f'net-sim-{algo}/prev_logs/all_logs/run_alpha_{sys.argv[3]}/recvd-flows-{wkld}-{sys.argv[3]}.txt'
        
        
        if not os.path.exists(path):
            print(f"Warning: Log file not found for {algo} at {path}")
            continue
            
        print(f"Reading {algo} from {path}...")
        
        try:
            with open(path, 'r') as f:
                for line in f:
                    tokens = line.strip().split()
                    if not tokens: continue

                    flowsize_s = next_token_value(tokens, 'flowsize:')
                    fct_slots_s = next_token_value(tokens, 'fct:')
                    
                    if not flowsize_s or not fct_slots_s: continue

                    try:
                        flowsize = int(flowsize_s)
                        fct_us = round(int(fct_slots_s) * 0.12, 3) 
                        
                        if flowsize < 100:
                            data_store[algo]['short'].append(fct_us)
                        elif flowsize > 1000:
                            data_store[algo]['long'].append(fct_us)
                    except ValueError:
                        continue
        except Exception as e:
            print(f"Error reading {path}: {e}")
            
    return data_store

def all_alpha_plot(algo):
    alpha = [0.2, 0.5, 0.8, 1, 2, 4, 8, 10, 16, 18, 20, 21, 25]
    data_store = {a: {'short': [], 'long': []} for a in alpha}
    
    for a in alpha:
        path = f'net-sim-{algo}/prev_logs/all_logs/run_alpha_{a}/recvd-flows-{sys.argv[1]}-{a}.txt'
        if not os.path.exists(path):
            print(f"Warning: Log file not found for {a} at {path}")
            continue
            
        print(f"Reading {a} from {path}...")
        
        try:
            with open(path, 'r') as f:
                for line in f:
                    tokens = line.strip().split()
                    if not tokens: continue

                    flowsize_s = next_token_value(tokens, 'flowsize:')
                    fct_slots_s = next_token_value(tokens, 'fct:')
                    
                    if not flowsize_s or not fct_slots_s: continue

                    try:
                        flowsize = int(flowsize_s)
                        fct_us = round(int(fct_slots_s) * 0.12, 3) 
                        
                        if flowsize < 100:
                            data_store[a]['short'].append(fct_us)
                        elif flowsize > 1000:
                            data_store[a]['long'].append(fct_us)
                    except ValueError:
                        continue
        except Exception as e:
            print(f"Error reading {path}: {e}")
            
    return data_store
def read_data(wkld):
    """Reads logs for all algos and returns a dictionary of data"""
    data_store = {algo: {'short': [], 'long': []} for algo in ALGOS}
    algo_run_no = {'credence':2, 'dt':5, 'abm':19, 'obm':5, 'occamy':15}
    for algo in ALGOS:
        # Assumes folder naming convention: net-sim-occamy/logs/...
        #path = f'net-sim-{algo}/logs/recvd-flows-{wkld}.txt'
        path = f'net-sim-{algo}/prev_logs/all_logs/run_{algo_run_no[algo]}/recvd-flows-{wkld}.txt'
        if algo == 'dt':
            path = f'net-sim-{algo}/prev_logs/all_logs/run_alpha_{sys.argv[2]}/recvd-flows-{wkld}-{sys.argv[2]}.txt'
        if algo == 'abm':
            path = f'net-sim-{algo}/prev_logs/all_logs/run_alpha_{sys.argv[3]}/recvd-flows-{wkld}-{sys.argv[3]}.txt'
        
        
        if not os.path.exists(path):
            print(f"Warning: Log file not found for {algo} at {path}")
            continue
            
        print(f"Reading {algo} from {path}...")
        
        try:
            with open(path, 'r') as f:
                for line in f:
                    tokens = line.strip().split()
                    if not tokens: continue

                    flowsize_s = next_token_value(tokens, 'flowsize:')
                    fct_slots_s = next_token_value(tokens, 'fct:')
                    
                    if not flowsize_s or not fct_slots_s: continue

                    try:
                        flowsize = int(flowsize_s)
                        fct_us = round(int(fct_slots_s) * 0.12, 3) 
                        
                        if flowsize < 100:
                            data_store[algo]['short'].append(fct_us)
                        elif flowsize > 1000:
                            data_store[algo]['long'].append(fct_us)
                    except ValueError:
                        continue
        except Exception as e:
            print(f"Error reading {path}: {e}")
            
    return data_store

def alpha_plot_interactive(data_store, data_obm, flow_type, wkld, algo):
    """Generates an interactive HTML alpha sweep plot using Plotly"""
    fig = go.Figure()

    x_percentiles = np.arange(XLIM_START, XLIM_END + 0.05, STEP)
    x_percentiles = x_percentiles[x_percentiles <= 100]

    colors = px.colors.qualitative.Dark24
    dash_styles = ['solid', 'dash', 'dot', 'dashdot', 'longdash', 'longdashdot']

    has_data = False

    # Plot all alpha curves
    for idx, a in enumerate(alpha):
        fcts = data_store[a][flow_type]
        if not fcts:
            continue

        has_data = True
        fcts.sort()
        y_values = np.percentile(fcts, x_percentiles)

        color = colors[idx % len(colors)]
        dash = dash_styles[idx % len(dash_styles)]

        fig.add_trace(go.Scatter(
            x=x_percentiles,
            y=y_values,
            mode='lines',
            name=f"{algo.upper()} alpha={a}",
            line=dict(color=color, dash=dash, width=2),
            hovertemplate=
            f"<b>{algo.upper()} alpha={a}</b><br>" +
            "Percentile: %{x:.1f}%<br>" +
            "FCT: %{y:.2f} us<extra></extra>"
        ))

    # Plot OBM baseline
    obm_fcts = data_obm['obm'][flow_type]
    if obm_fcts:
        has_data = True
        obm_fcts.sort()
        obm_y_values = np.percentile(obm_fcts, x_percentiles)

        fig.add_trace(go.Scatter(
            x=x_percentiles,
            y=obm_y_values,
            mode='lines',
            name="OBM baseline",
            line=dict(color='black', dash='solid', width=4),
            hovertemplate=
            "<b>OBM baseline</b><br>" +
            "Percentile: %{x:.1f}%<br>" +
            "FCT: %{y:.2f} us<extra></extra>"
        ))

    if not has_data:
        print(f"No valid data found for {flow_type} flows.")
        return

    fig.update_layout(
        title=f'{algo.upper()} Alpha Sweep vs OBM ({flow_type.capitalize()} flows, Load: {wkld})',
        xaxis_title='Percentile',
        yaxis_title='Flow Completion Time (us)',
        xaxis=dict(range=[XLIM_START, 100]),
        template='plotly_white',
        hovermode="x unified"
    )

    out_file = f'interactive_fct_{flow_type}_{wkld}_alpha_{algo}_with_obm.html'
    fig.write_html(out_file)
    print(f"Interactive plot saved to: {out_file}")

def plot_interactive(data_store, flow_type, wkld):
    """Generates an interactive HTML plot using Plotly"""
    fig = go.Figure()
    
    # Styles mapped to Plotly colors/dashes
    # Added Occamy style
    styles = {
        'credence': {'color': 'blue',   'dash': 'solid'},
        'dt':       {'color': 'red',    'dash': 'dash'},
        'abm':      {'color': 'green',  'dash': 'dashdot'},
        'obm':      {'color': 'orange', 'dash': 'dot'},
        'occamy':   {'color': 'purple', 'dash': 'solid'} 
    }

    x_percentiles = np.arange(XLIM_START, XLIM_END + 0.05, STEP)
    x_percentiles = x_percentiles[x_percentiles <= 100]

    has_data = False
    
    for algo in ALGOS:
        fcts = data_store[algo][flow_type]
        if not fcts:
            continue
            
        has_data = True
        fcts.sort()
        y_values = np.percentile(fcts, x_percentiles)
        
        s = styles.get(algo, {'color': 'black', 'dash': 'solid'})
        
        # Add Trace
        fig.add_trace(go.Scatter(
            x=x_percentiles,
            y=y_values,
            mode='lines',
            name=algo.upper(),
            line=dict(color=s['color'], dash=s['dash'], width=2),
            hovertemplate=
            f"<b>{algo.upper()}</b><br>" +
            "Percentile: %{x:.1f}%<br>" +
            "FCT: %{y:.2f} us<extra></extra>"
        ))

    if not has_data:
        print(f"No valid data found for {flow_type} flows.")
        return

    # Layout Updates
    fig.update_layout(
        title=f'FCT Tail Distribution ({flow_type.capitalize()} flows, Load: {wkld})',
        xaxis_title='Percentile',
        yaxis_title='Flow Completion Time (us)',
        xaxis=dict(range=[XLIM_START, 100]),
        template='plotly_white',
        hovermode="x unified" # Shows all lines' values when hovering over one X point
    )

    out_file = f'interactive_fct_{flow_type}_{wkld}.html'
    fig.write_html(out_file)
    print(f"Interactive plot saved to: {out_file}")




def main():
    if len(sys.argv) < 2:
        print("Usage: python3 plot_interactive.py <wkld_suffix>")
        sys.exit(1)
        
    wkld = sys.argv[1]
    #data = read_data(wkld)
    data_alpha_dt = all_alpha_plot(algo='dt')
    data_alpha_abm = all_alpha_plot(algo='abm')
    data_alpha_occamy = all_alpha_plot(algo='occamy')
    data_obm = read_obm(wkld)
    # alpha_dt = sys.argv[2]
    # alpha_abm = sys.argv[3]
    
    # plot_interactive(data, 'short', wkld)
    # plot_interactive(data, 'long', wkld)
    alpha_plot_interactive(data_alpha_dt, data_obm,'short', wkld,'dt')
    alpha_plot_interactive(data_alpha_abm,data_obm,'short', wkld,'abm')
    alpha_plot_interactive(data_alpha_occamy,data_obm,'short', wkld,'occamy')
if __name__ == "__main__":
    main()