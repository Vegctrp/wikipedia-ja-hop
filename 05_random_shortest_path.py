import pickle
from tqdm import tqdm
import networkx as nx
import random

if __name__ == "__main__":
    with open("data/tmp_parsed.pkl", "rb") as f:
        all_links = pickle.load(f)

    G = nx.DiGraph()
    for title, links in tqdm(all_links.items()):
        for link in links:
            G.add_edge(title, link)
    
    nodes = list(G.nodes())
    num_samples = 100000
    results = []

    for _ in tqdm(range(num_samples)):
        src, dst = random.sample(nodes, 2)
        try:
            path = nx.shortest_path(G, source=src, target=dst)
            hop_count = len(path) - 1
            results.append(hop_count)
        except nx.NetworkXNoPath:
            results.append(-1)
    
    within_6 = sum(1 for r in results if 0 <= r <= 6)
    print(f"6hop以内に到達できた割合: {within_6 / len(results)}")