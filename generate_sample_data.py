import os
import json
import random
import uuid
from datetime import datetime, timedelta

# Create the output directory if it doesn't exist
os.makedirs("sample_data", exist_ok=True)

# Fixed start time for consistent relative timestamps (e.g., 2 hours ago from now)
base_time = datetime.utcnow() - timedelta(hours=2)

# Lists to store generated data
video_playback = []
shoppable_interactions = []
ai_performance = []
external_scraping = []
commerce_transactions = []
revenue_attribution = []

# --- 1. Video Playback Metrics (20 documents) ---
# Goal: startup_time_ms avg ~850ms, buffer_events avg ~1.2, completion_rate avg ~83%
video_ids = [f"vid_{i:03d}" for i in range(1, 6)]
user_ids = [f"usr_{i:03d}" for i in range(1, 50)]

# Predefined buffer events list to average exactly 1.2:
# Sum = 24. 24 / 20 = 1.2
buffer_events_pool = [0]*5 + [1]*8 + [2]*5 + [3]*2
random.shuffle(buffer_events_pool)

# Predefined startup times to average exactly 850ms:
# Sum = 17,000ms. 17,000 / 20 = 850
startup_times = [
    710, 730, 750, 780, 800, 820, 830, 840, 840, 850,
    850, 860, 860, 870, 880, 900, 920, 950, 970, 1010
]
random.shuffle(startup_times)

# Predefined completion rates to average exactly 0.83 (83%):
# Sum = 16.6. 16.6 / 20 = 0.83
completion_rates = [
    1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.95, 0.90,
    0.85, 0.80, 0.75, 0.70, 0.65, 0.60, 0.55, 0.50, 0.20, 0.15
]
random.shuffle(completion_rates)

for i in range(20):
    timestamp = base_time + timedelta(minutes=i*5 + random.randint(0, 30))
    video_playback.append({
        "timestamp": timestamp.isoformat() + "Z",
        "video_id": random.choice(video_ids),
        "user_id": random.choice(user_ids),
        "startup_time_ms": startup_times[i],
        "buffer_events": buffer_events_pool[i],
        "completion_rate": round(completion_rates[i], 2)
    })

# --- 2. Shoppable Interactions (10 documents) ---
# Goal: 50% conversion from video views (10 interactions for 20 playbacks)
interaction_users = random.sample(user_ids, 10)
platforms = ["ZOZOTOWN", "Mercari", "Uber Eats"]
touchpoints = ["video_overlay", "description", "comment"]

for i in range(10):
    timestamp = datetime.fromisoformat(video_playback[i]["timestamp"].replace("Z", "")) + timedelta(seconds=random.randint(10, 300))
    shoppable_interactions.append({
        "timestamp": timestamp.isoformat() + "Z",
        "video_id": video_playback[i]["video_id"],
        "user_id": interaction_users[i],
        "item_id": f"item_{random.randint(100, 999)}",
        "detection": {
            "method": "Gemini Live" if i % 2 == 0 else "Google Lens",
            "confidence": round(random.uniform(0.85, 0.98), 2)
        },
        "user": {
            "action": "click" if i % 3 != 0 else "cart"
        }
    })

# --- 3. Commerce Transactions (9 documents) ---
# Goal: Interaction -> Purchase rate ~87% (9 purchases from 10 interactions is 90%)
# Goal: Avg conversion time ~75 seconds
# Predefined conversion durations in seconds to average exactly 75s:
# Sum = 675s. 675 / 9 = 75
conversion_durations = [45, 55, 60, 65, 70, 75, 85, 100, 120]
random.shuffle(conversion_durations)

# Fixed platforms for the 9 transactions (4 ZOZOTOWN, 3 Mercari, 2 Uber Eats)
transaction_platforms = ["ZOZOTOWN"]*4 + ["Mercari"]*3 + ["Uber Eats"]*2
random.shuffle(transaction_platforms)

transaction_ids = []
for i in range(9):
    tx_id = f"tx_{uuid.uuid4().hex[:8]}"
    transaction_ids.append(tx_id)
    
    interaction_time = datetime.fromisoformat(shoppable_interactions[i]["timestamp"].replace("Z", ""))
    timestamp = interaction_time + timedelta(seconds=conversion_durations[i])
    
    commerce_transactions.append({
        "timestamp": timestamp.isoformat() + "Z",
        "transaction": {
            "id": tx_id,
            "status": "completed",
            "amount": random.randint(3000, 15000)
        },
        "commerce": {
            "platform": transaction_platforms[i]
        },
        "user_id": shoppable_interactions[i]["user_id"]
    })

# --- 4. Revenue Attribution (9 documents) ---
# Attribution for each of the 9 transactions.
# touchpoints: 5 video_overlay, 3 description, 1 comment
attribution_touchpoints = ["video_overlay"]*5 + ["description"]*3 + ["comment"]*1
random.shuffle(attribution_touchpoints)

creators = [f"creator_{i:03d}" for i in range(1, 6)]

for i in range(9):
    tx = commerce_transactions[i]
    timestamp = datetime.fromisoformat(tx["timestamp"].replace("Z", ""))
    amount = tx["transaction"]["amount"]
    
    # Commission is ~10% of the transaction amount
    commission = int(amount * random.uniform(0.08, 0.12))
    
    revenue_attribution.append({
        "timestamp": timestamp.isoformat() + "Z",
        "transaction_id": tx["transaction"]["id"],
        "creator_id": random.choice(creators),
        "revenue": {
            "commission_amount": commission
        },
        "attribution": {
            "touchpoint": attribution_touchpoints[i]
        }
    })

# --- 5. AI Detection Performance (40 documents) ---
# Goal: Gemini Live latency ~110ms, Google Lens latency ~162ms, avg confidence ~0.92
# 20 documents for Gemini Live (Avg 110ms), 20 documents for Google Lens (Avg 162ms)
# Predefined Gemini Live latencies to average exactly 110ms:
# Sum = 2200ms / 20 = 110
gemini_latencies = [
    95, 98, 101, 103, 105, 107, 108, 109, 110, 110,
    110, 111, 112, 113, 115, 117, 119, 122, 125, 128
]
random.shuffle(gemini_latencies)

# Predefined Google Lens latencies to average exactly 162ms:
# Sum = 3240ms / 20 = 162
lens_latencies = [
    142, 146, 150, 153, 155, 157, 159, 160, 161, 162,
    162, 163, 164, 165, 167, 169, 171, 174, 178, 182
]
random.shuffle(lens_latencies)

# Predefined confidence scores to average exactly 0.92:
# Sum = 36.8 / 40 = 0.92
confidences = [
    0.88, 0.89, 0.89, 0.90, 0.90, 0.90, 0.91, 0.91, 0.91, 0.91,
    0.92, 0.92, 0.92, 0.92, 0.92, 0.92, 0.92, 0.92, 0.92, 0.92,
    0.92, 0.92, 0.92, 0.92, 0.92, 0.92, 0.93, 0.93, 0.93, 0.93,
    0.93, 0.93, 0.93, 0.94, 0.94, 0.94, 0.94, 0.95, 0.95, 0.96
]
random.shuffle(confidences)

for i in range(40):
    timestamp = base_time + timedelta(minutes=i*3 + random.randint(0, 10))
    is_gemini = (i % 2 == 0)
    service = "Gemini Live" if is_gemini else "Google Lens"
    latency = gemini_latencies[i // 2] if is_gemini else lens_latencies[i // 2]
    
    ai_performance.append({
        "timestamp": timestamp.isoformat() + "Z",
        "frame_id": f"frame_{1000 + i}",
        "api": {
            "service": service,
            "latency_ms": latency
        },
        "detection": {
            "confidence_avg": confidences[i]
        }
    })

# --- 6. External API Scraping (25 documents) ---
# Platforms: ZOZOTOWN (10), Mercari (8), Uber Eats (7)
# 1 rate limit hit, 1 scraping failure.
scraping_platforms = ["ZOZOTOWN"]*10 + ["Mercari"]*8 + ["Uber Eats"]*7
random.shuffle(scraping_platforms)

for i in range(25):
    timestamp = base_time + timedelta(minutes=i*5 + random.randint(0, 20))
    target = scraping_platforms[i]
    
    # Introduce 1 failure and 1 rate limit hit for interesting dashboard graphs
    success = False if i == 12 else True
    rate_limit_hit = True if i == 18 else False
    
    external_scraping.append({
        "timestamp": timestamp.isoformat() + "Z",
        "api": {
            "target": target
        },
        "scraping": {
            "success": success,
            "latency_ms": random.randint(120, 450) if success else random.randint(1000, 3000)
        },
        "rate_limit": {
            "hit": rate_limit_hit
        }
    })

# --- Save Individual JSON Files ---
files_data = {
    "sample_data/video_playback_metrics.json": video_playback,
    "sample_data/shoppable_interactions.json": shoppable_interactions,
    "sample_data/ai_detection_performance.json": ai_performance,
    "sample_data/external_api_scraping.json": external_scraping,
    "sample_data/commerce_transactions.json": commerce_transactions,
    "sample_data/revenue_attribution.json": revenue_attribution
}

for filepath, data in files_data.items():
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Created {filepath}")

# --- Generate Elasticsearch Bulk ndjson File ---
# Format requires an index metadata line followed by the document line.
bulk_filepath = "sample_data/bulk_import.ndjson"

index_mapping_names = {
    "sample_data/video_playback_metrics.json": "video-playback-metrics",
    "sample_data/shoppable_interactions.json": "shoppable-interactions",
    "sample_data/ai_detection_performance.json": "ai-detection-performance",
    "sample_data/external_api_scraping.json": "external-api-scraping",
    "sample_data/commerce_transactions.json": "commerce-transactions",
    "sample_data/revenue_attribution.json": "revenue-attribution"
}

total_docs = 0
with open(bulk_filepath, "w", encoding="utf-8") as f:
    for filepath, docs in files_data.items():
        index_name = index_mapping_names[filepath]
        for doc in docs:
            # Metadata line
            meta = {"index": {"_index": index_name}}
            f.write(json.dumps(meta) + "\n")
            # Document line
            f.write(json.dumps(doc) + "\n")
            total_docs += 1

print(f"Created {bulk_filepath} with {total_docs} documents (Total across 6 indices: 113).")
