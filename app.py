import streamlit as st
import pandas as pd
import networkx as nx

st.title("Shortest Path Finder")

# Directly read local CSV file
df = pd.read_csv("optimized_data.csv")  # Change filename if needed

@st.cache_resource
def build_graph(df):
    G = nx.DiGraph()
    for _, row in df.iterrows():
        G.add_edge(
            row['from_stop'],
            row['to_stop'],
            distance=row['d'],
            duration=row['duration_avg'],
            route_diversity=row['route_diversity']
        )
    return G

G = build_graph(df)

# Node options and selector boxes
node_options = sorted(set(df['from_stop']).union(set(df['to_stop'])))
start_node = st.selectbox("Select Start Node", node_options)
end_node = st.selectbox("Select End Node", node_options)

def get_shortest_path(G, start, end):
    path = nx.dijkstra_path(G, source=start, target=end, weight='distance')
    total_distance = sum(G[u][v]['distance'] for u, v in zip(path[:-1], path[1:]))
    total_duration = sum(G[u][v]['duration'] for u, v in zip(path[:-1], path[1:]))
    total_route_diversity = sum(G[u][v]['route_diversity'] for u, v in zip(path[:-1], path[1:]))
    return {
        'path': path,
        'total_distance': total_distance,
        'total_duration': total_duration,
        'total_route_diversity': total_route_diversity
    }

if st.button("Find Shortest Path"):
    try:
        result = get_shortest_path(G, start_node, end_node)
        st.write(f"**Shortest path:** {result['path']}")
        st.write(f"**Total distance (km):** {result['total_distance']/1000:.2f}")
        st.write(f"**Total duration (hr):** {result['total_duration']/60:.2f}")
        st.write(f"**Total route diversity:** {result['total_route_diversity']}")
    except Exception as e:
        st.error(f"Path not found or error: {e}")


