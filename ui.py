import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from graph import DeliveryGraph
from optimizer import RouteOptimizer

st.set_page_config(page_title="Nexus Logistics", layout="wide", page_icon="🛰️")

st.markdown("""
<style>
    .stApp {
        background-color: #0a0e17 !important;
        background-image: radial-gradient(circle at 50% 0%, #111a2e 0%, #0a0e17 70%);
        color: #e2e8f0 !important;
        font-family: 'Inter', sans-serif;
    }
    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.6) !important;
        backdrop-filter: blur(12px);
        border-right: 1px solid #1e293b;
    }
    h1, h2, h3 {
        color: #38bdf8 !important;
        font-weight: 700 !important;
        text-shadow: 0 0 20px rgba(56, 189, 248, 0.2);
    }
    .stButton>button {
        background: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.4) !important;
    }
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.6) !important;
    }
    div[data-testid="stMetricValue"] {
        color: #10b981 !important;
        font-size: 2.2rem !important;
        font-weight: 800 !important;
        text-shadow: 0 0 15px rgba(16, 185, 129, 0.3) !important;
    }
    div[data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        background-color: transparent !important;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #0f172a !important;
        border-radius: 8px 8px 0 0 !important;
        border: 1px solid #1e293b !important;
        border-bottom: none !important;
        color: #64748b !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1e293b !important;
        color: #38bdf8 !important;
        border-top: 2px solid #38bdf8 !important;
    }
    hr {
        border-color: #1e293b !important;
    }
</style>
""", unsafe_allow_html=True)

def build_sample_graph():
    g = DeliveryGraph()
    
    nodes_info = {
        'Srinagar': (0, 10),
        'Himachal': (-1.5, 7.5),
        'Delhi': (0, 5),
        'Jaipur': (-2, 4),
        'Ahmedabad': (-4, 2),
        'Mumbai': (-3, -1),
        'Bengaluru': (-1, -5),
        'Kanyakumari': (-0.5, -8),
        'Chennai': (2, -4),
        'Kolkata': (5, 2),
        'Guwahati': (8, 4),
        'Pune': (-2.5, -0.5),
        'Hyderabad': (0, -2.5),
        'Lucknow': (2, 6),
        'Patna': (4, 5),
        'Bhopal': (0, 2)
    }

    for node, (x, y) in nodes_info.items():
        g.add_node(node, x, y)
        
    edges = [
        ('Srinagar', 'Himachal', 4.5, 8),
        ('Himachal', 'Delhi', 3.5, 7),
        ('Delhi', 'Jaipur', 2.8, 5),
        ('Delhi', 'Kolkata', 15.0, 24),
        ('Delhi', 'Mumbai', 14.1, 22),
        ('Jaipur', 'Ahmedabad', 6.7, 12),
        ('Ahmedabad', 'Mumbai', 5.2, 9),
        ('Mumbai', 'Bengaluru', 9.8, 16),
        ('Mumbai', 'Chennai', 13.3, 22),
        ('Bengaluru', 'Chennai', 3.5, 6),
        ('Bengaluru', 'Kanyakumari', 6.6, 11),
        ('Chennai', 'Kolkata', 16.6, 28),
        ('Kolkata', 'Guwahati', 9.8, 18),
        ('Jaipur', 'Mumbai', 11.5, 18),
        ('Delhi', 'Ahmedabad', 9.2, 14),
        ('Kolkata', 'Bengaluru', 18.2, 32),
        ('Delhi', 'Bengaluru', 20.5, 36),
        ('Jaipur', 'Kolkata', 14.5, 25),
        ('Mumbai', 'Pune', 2.0, 3),
        ('Pune', 'Hyderabad', 5.5, 9),
        ('Hyderabad', 'Bengaluru', 6.0, 10),
        ('Delhi', 'Lucknow', 4.5, 7),
        ('Lucknow', 'Patna', 5.0, 8),
        ('Patna', 'Kolkata', 5.5, 9),
        ('Delhi', 'Bhopal', 7.0, 12),
        ('Bhopal', 'Hyderabad', 8.5, 14)
    ]
    for u, v, d, t in edges:
        g.add_edge(u, v, d, t)
        
    return g

def plot_graph(graph, path=None):
    G = nx.Graph()
    pos = {}
    node_colors = []
    
    for node, coords in graph.coordinates.items():
        G.add_node(node)
        pos[node] = coords
        
        if node in ['Srinagar', 'Himachal', 'Delhi', 'Jaipur', 'Lucknow']:
            node_colors.append('#f59e0b')
        elif node in ['Ahmedabad', 'Mumbai', 'Pune', 'Bhopal']:
            node_colors.append('#0ea5e9')
        elif node in ['Kolkata', 'Guwahati', 'Patna']:
            node_colors.append('#10b981')
        else:
            node_colors.append('#8b5cf6')
        
    for u in graph.graph:
        for v in graph.graph[u]:
            G.add_edge(u, v)

    bg_color = '#0a0e17'
    text_color = '#f8fafc'
    edge_base = '#1e293b'

    fig, ax = plt.subplots(figsize=(14, 12)) 
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=edge_base, width=2.0, style='dashed')
    
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=2000, edgecolors='#334155', linewidths=2)
    
    wrapped_labels = {n: n.replace(' ', '\n') for n in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels=wrapped_labels, ax=ax, font_size=11, font_color=text_color, font_family='sans-serif', font_weight='bold')
    
    if path and len(path) > 1:
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='#38bdf8', width=9.0, alpha=0.3)
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='#e0f2fe', width=3.5)
        
        nx.draw_networkx_nodes(G, pos, nodelist=[path[0]], node_color='#22c55e', node_size=3000, edgecolors='#ffffff', linewidths=3)
        if len(path) > 1:
            nx.draw_networkx_nodes(G, pos, nodelist=[path[-1]], node_color='#ef4444', node_size=3000, edgecolors='#ffffff', linewidths=3)

    plt.axis('off')
    plt.tight_layout(pad=0)
    return fig

if 'graph' not in st.session_state or len(st.session_state.graph.graph) != 16:
    st.session_state.graph = build_sample_graph()
    st.session_state.optimizer = RouteOptimizer(st.session_state.graph)

st.sidebar.image("https://img.icons8.com/fluency/96/000000/network.png", width=60)
st.sidebar.markdown("## ⚙️ Control Panel")
st.sidebar.markdown("---")

mode = st.sidebar.radio("📍 Routing Mode", ["Single Hub-to-Hub", "Multi-Delivery (TSP)"])
weight_type = st.sidebar.selectbox("⚖️ Optimize Target", ["distance", "time"])
algorithm = st.sidebar.selectbox("🧪 AI Engine", ["A*", "Dijkstra"]) if mode == "Single Hub-to-Hub" else "A* (with TSP Heuristic)"

nodes = list(st.session_state.graph.graph.keys())
start_node = st.sidebar.selectbox("🟢 Origin Dispatch", nodes, index=nodes.index('Delhi'))

if mode == "Single Hub-to-Hub":
    end_node = st.sidebar.selectbox("🔴 Destination", nodes, index=nodes.index('Bengaluru'))
    delivery_nodes = []
else:
    delivery_nodes = st.sidebar.multiselect("🟠 Waypoints", nodes, default=['Jaipur', 'Mumbai', 'Chennai'])
    end_node = None

st.sidebar.markdown("---")

st.sidebar.subheader("🚧 Live Traffic & Weather Impacts")
col_a, col_b = st.sidebar.columns(2)
with col_a:
    traffic_edge_u = st.selectbox("Delay Source", nodes, index=nodes.index('Delhi'))
with col_b:
    traffic_edge_v = st.selectbox("Delay Target", nodes, index=nodes.index('Mumbai'))
    
traffic_multiplier = st.sidebar.slider("Congestion Severity (1x = Normal)", 1.0, 5.0, 1.0, 0.5)

st.session_state.optimizer.reset_traffic()
if traffic_multiplier > 1.0:
    st.session_state.optimizer.simulate_traffic(traffic_edge_u, traffic_edge_v, traffic_multiplier)
    st.sidebar.warning(f"⚠️ Extreme delays detected between {traffic_edge_u} and {traffic_edge_v}. Reweighting network...")

path = None

if st.sidebar.button("🚀 INITIATE ROUTING PROTOCOL", use_container_width=True):
    with st.spinner("Quantum routing matrix analyzing permutations..."):
        if mode == "Single Hub-to-Hub":
            path, _ = st.session_state.optimizer.optimize_single_route(start_node, end_node, algorithm, weight_type)
        else:
            if not delivery_nodes:
                st.sidebar.error("Select logistical stops first!")
            else:
                path, _ = st.session_state.optimizer.optimize_multi_delivery(start_node, delivery_nodes, weight_type)

st.title("🛰️ Nexus Logistics Intelligence")
st.markdown("##### Next-Generation Freight Routing & Satellite Simulation Matrix")
st.markdown("<br>", unsafe_allow_html=True)

if path:
    dist, time, metric_cost = st.session_state.optimizer.get_route_metrics(path)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("📏 Total Distance", f"{dist*100:.0f} km")
    m2.metric("⏱️ Est. Travel Time", f"{time:.1f} Hr")
    m3.metric("💳 Freight Cost", f"₹{metric_cost*100:,.0f}")
    m4.metric("🔗 Operational Tiers", f"{len(path)-1} Legs")
else:
    st.info("System currently in standby. Awaiting routing parameters and initiation command.")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["🗺️ Holographic Network Map", "📋 Logistics Manifest", "🤖 Algorithm Telemetry"])

with tab1:
    st.markdown("#### Real-time Satellite Overview")
    fig = plot_graph(st.session_state.graph, path)
    st.pyplot(fig)

with tab2:
    st.markdown("#### Sequential Waypoint Data")
    if path:
        st.success(f"**Optimal Trajectory Identified:**")
        
        path_flow = ""
        for i, p in enumerate(path):
            if i == 0:
                path_flow += f"🟢 **{p}**"
            elif i == len(path) - 1:
                path_flow += f" ➔ 🔴 **{p}**"
            else:
                path_flow += f" ➔ 🟠 **{p}**"
        
        st.markdown(f"<div style='font-size: 1.2rem; padding: 15px; background: rgba(30,41,59,0.5); border-radius: 8px; border: 1px solid #334155;'>{path_flow}</div>", unsafe_allow_html=True)
        
        st.markdown("<br>##### Detailed Leg Breakdown:", unsafe_allow_html=True)
        for i in range(len(path)-1):
            u, v = path[i], path[i+1]
            edge_data = st.session_state.graph.graph[u][v]
            st.markdown(f"- Leg {i+1}: **{u}** to **{v}** (Dist: {edge_data['distance']} units, Time: {edge_data['time']} hrs)")
    else:
        st.warning("No trajectory computed. Please initiate routing.")

with tab3:
    st.markdown('''
    #### Architectural Breakdown
    - **A* Pathfinding:** Utilizes Euclidean spatial heuristics (latitude/longitude projections) to dramatically speed up point-to-point processing over standard Dijkstra. Highly efficient for continental-scale hub routing.
    - **Dynamic Traffic Meshing:** Edge weights dynamically adjust in real-time. If the `(distance, time)` matrix encounters simulated congestion multipliers, the A* engine instantly recalculates to bypass the hot zone.
    - **Multi-hub DP & Heuristics:** Calculates the Traveling Salesperson Problem (TSP) using a computationally inexpensive nearest-neighbor heuristic paired with A* cache routing.
    ''')
