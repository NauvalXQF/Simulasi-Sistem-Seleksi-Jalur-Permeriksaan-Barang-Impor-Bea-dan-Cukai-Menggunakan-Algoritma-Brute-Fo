import time
import random
import heapq
from collections import deque

# Fungsi untuk membangkitkan data dummy
def generate_data(n):
    # Tiap barang punya ID dan Risk Score (1-100)
    return [{'id': i, 'risk': random.randint(1, 100)} for i in range(n)]

# Fungsi aturan penentuan jalur Bea Cukai
def assign_lane(risk):
    if risk > 75:
        return 'Merah'
    elif risk >= 40:
        return 'Kuning'
    else:
        return 'Hijau'

# ==========================================
# IMPLEMENTASI ALGORITMA
# ==========================================

def brute_force(data):
    unprocessed = data.copy()
    processed = []
    # Mencari nilai tertinggi berulang kali hingga array kosong
    while unprocessed:
        max_idx = 0
        for i in range(1, len(unprocessed)):
            if unprocessed[i]['risk'] > unprocessed[max_idx]['risk']:
                max_idx = i
        item = unprocessed.pop(max_idx)
        item['jalur'] = assign_lane(item['risk'])
        processed.append(item)
    return processed

def greedy_sort(data):
    # Mengurutkan data (sorting) lalu dialokasikan
    sorted_data = sorted(data, key=lambda x: x['risk'], reverse=True)
    processed = []
    for item in sorted_data:
        item['jalur'] = assign_lane(item['risk'])
        processed.append(item)
    return processed

def bfs_queue(data):
    # Menggunakan struktur Queue (First In First Out)
    queue = deque(data)
    processed = []
    while queue:
        item = queue.popleft()
        item['jalur'] = assign_lane(item['risk'])
        processed.append(item)
    return processed

def dfs_stack(data):
    # Menggunakan struktur Stack (Last In First Out)
    stack = data.copy()
    processed = []
    while stack:
        item = stack.pop()
        item['jalur'] = assign_lane(item['risk'])
        processed.append(item)
    return processed

def priority_queue(data):
    # Menggunakan Max-Heap (Python defaultnya Min-Heap, jadi risk diminuskan)
    pq = []
    for item in data:
        heapq.heappush(pq, (-item['risk'], item['id'], item))
    
    processed = []
    while pq:
        risk_neg, item_id, item = heapq.heappop(pq)
        item['jalur'] = assign_lane(item['risk'])
        processed.append(item)
    return processed

# ==========================================
# PROSEDUR PENGUJIAN
# ==========================================

def run_experiment(scale_name, num_items):
    print(f"\n--- Menguji Skala {scale_name} ({num_items} Data) ---")
    data = generate_data(num_items)
    
    algorithms = {
        "Brute Force": brute_force,
        "Greedy": greedy_sort,
        "BFS": bfs_queue,
        "DFS": dfs_stack,
        "Priority Queue": priority_queue
    }

    for algo_name, func in algorithms.items():
        # Peringatan untuk Brute Force pada data besar
        if algo_name == "Brute Force" and num_items > 10000:
            print(f"{algo_name:15} : Di-skip (Terlalu lama/O(N^2) akan memakan waktu berjam-jam)")
            continue

        start_time = time.time()
        func(data)
        end_time = time.time()
        
        # Konversi ke milidetik
        time_ms = (end_time - start_time) * 1000
        print(f"{algo_name:15} : {time_ms:.2f} ms")

# Menjalankan pengujian untuk 3 skala
if __name__ == "__main__":
    run_experiment("Kecil", 1000)
    run_experiment("Menengah", 10000)
    run_experiment("Besar", 100000)