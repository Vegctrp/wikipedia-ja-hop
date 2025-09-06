import pickle
from tqdm import tqdm
import networkx as nx


if __name__ == "__main__":
    with open("data/tmp_parsed.pkl", "rb") as f:
        all_links = pickle.load(f)

    G = nx.DiGraph()
    for title, links in tqdm(all_links.items()):
        for link in links:
            G.add_edge(title, link)
    
    paths = nx.all_shortest_paths(G, source="イェヴレのヤギ", target="コンパクト空間")
    for path in paths:
        print(path)