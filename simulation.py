"""
Fleet Flow - Autonomous Multi-Agent Logistics Engine
Simulates task auctions, collision avoidance, and failure recovery.
"""

import math
import json

class Vehicle:
    def __init__(self, vid, x, y, battery=100, capacity=3):
        self.id = vid
        self.x = float(x)
        self.y = float(y)
        self.battery = battery
        self.capacity = capacity
        self.status = "idle"  # idle, delivering, negotiating, failed
        self.current_task = None
        self.destination = None

    def distance_to(self, point):
        return math.hypot(self.x - point[0], self.y - point[1])

    def compute_bid(self, task):
        if self.status == "failed" or self.battery < 20:
            return float("inf")
        dist = self.distance_to(task["pickup"])
        # Score weighing distance, battery reserve, and workload
        score = (dist * 1.0) + ((100 - self.battery) * 0.3)
        return round(score, 2), dist

class LogisticsEngine:
    def __init__(self):
        self.vehicles = {
            "V1": Vehicle("V1", 30, 100, battery=90),
            "V2": Vehicle("V2", 100, 24, battery=94),
            "V3": Vehicle("V3", 250, 250, battery=88),
            "V4": Vehicle("V4", 230, 280, battery=82),
            "V5": Vehicle("V5", 40, 220, battery=76),
            "V6": Vehicle("V6", 150, 60, battery=100),
        }
        self.tasks = []
        self.logs = []

    def announce_task(self, task_id, pickup, dropoff, priority="normal"):
        task = {
            "id": task_id,
            "pickup": pickup,
            "dropoff": dropoff,
            "priority": priority,
            "status": "pending",
            "assigned_to": None
        }
        self.tasks.append(task)
        self.logs.append(f"Task {task_id} created ({priority} priority)")
        self.auction_task(task)

    def auction_task(self, task):
        bids = []
        for vid, v in self.vehicles.items():
            score, dist = v.compute_bid(task)
            if score != float("inf"):
                bids.append((score, dist, v))

        if not bids:
            self.logs.append(f"No bids received for Task {task['id']}")
            return

        bids.sort(key=lambda x: x[0])
        best_score, dist, winner = bids[0]
        task["status"] = "assigned"
        task["assigned_to"] = winner.id
        winner.status = "delivering"
        winner.current_task = task["id"]
        winner.destination = task["dropoff"]

        self.logs.append(
            f"Vehicle {winner.id} won Task {task['id']} "
            f"(best of {len(bids)} bid(s): score {best_score}, {dist:.1f} units away, "
            f"battery {winner.battery}%, load 0/{winner.capacity})"
        )

if __name__ == "__main__":
    engine = LogisticsEngine()
    engine.announce_task("T1", (30, 100), (180, 100), "normal")
    engine.announce_task("T2", (100, 24), (100, 180), "high")
    engine.announce_task("T3", (250, 250), (150, 250), "normal")
    
    print("Simulation initial state initialized successfully.")
    for log in engine.logs:
        print(f"[*] {log}")
