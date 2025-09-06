import pickle
from collections import deque, Counter

if __name__ == "__main__":
    with open("data/tmp_parsed.pkl", "rb") as f:
        all_links = pickle.load(f)

    start = "大谷翔平"

    visited = {title:-1 for title,_ in all_links.items()}
    queue = deque([(start, 0)])
    while queue:
        current, depth = queue.popleft()
        if visited[current] != -1:
            continue
        visited[current] = depth
        for neighbor in all_links[current]:
            if visited[neighbor] == -1:
                queue.append((neighbor, depth+1))
    
    with open("data/ohtani_nhop.txt", "w") as f:
        for title, depth in visited.items():
            print(f"{title}: {depth}", file=f)

    depths = [d for d in visited.values()]
    depth_count = Counter(depths)
    print(depth_count)