# Fleet Flow: Autonomous Logistics & Self-Healing Multi-Agent Simulator

An event-driven autonomous multi-agent fleet simulation showcasing decentralized task allocation via the Contract Net Protocol (CNP), distributed intersection conflict resolution, and real-time self-healing upon vehicle breakdown.

---

## Key Features

1. **Contract Net Protocol (Auction-based Task Allocation)**:
   - Dynamic task announcement, cost bidding, and contract award.
   - Bidding metric evaluates distance, remaining battery charge, and current payload capacity.
2. **Decentralized Intersection Negotiation**:
   - Vehicles negotiate access to intersection choke points ($I_1$, $I_2$) peer-to-peer (first-arrival priority) without central signal control.
3. **Self-Healing Fault Tolerance**:
   - Detects mid-transit mechanical failure (e.g., $V_3$ breakdown).
   - Automatically releases stranded cargo and initiates an emergency re-auction to the closest available agent ($V_4$).
4. **Interactive Command Center**:
   - Real-time SVG spatial telemetry grid.
   - Scrubbable timeline, stepping mode with decision inspector, and fleet analytics.

---

## Project Structure

```text
fleet-flow/
├── index.html            # Single-page interactive command center & visualizer
├── simulation.py         # Multi-agent simulation engine & telemetry generator
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

---

## Quick Start

### 1. View the Web Visualizer
Simply open `index.html` in any web browser, or host it on **GitHub Pages** / **Vercel**.

### 2. Run the Simulation Engine
```bash
# Clone the repository
git clone https://github.com/KritikaE/fleet-flow.git
cd fleet-flow

# Run the simulation engine
python simulation.py
```
