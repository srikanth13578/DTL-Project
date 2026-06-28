# FocusFlowPro: Public Transport Overcrowding & Route Analytics Dashboard

An interactive, data-driven web application built for the Continuous Internal Evaluation (CIE). **FocusFlowPro** provides real-time simulation and analytical tracking of commuter density, vehicle capacity optimization, and route congestion metrics to help manage public transport overcrowding.

---

## 📊 CIE Submission vs SEE Roadmap

To ensure a structured development cycle, the project features are divided into evaluation milestones:

| Feature Status | Module | Description | Target Evaluation |
| :--- | :--- | :--- | :--- |
| 🟢 **Live** | Overcrowding Dashboard | Interactive occupancy metrics, live capacity alerts, and passenger density visualizations. | **CIE Milestone** |
| 🟢 **Live** | Transport Routing Core | Dynamic route analysis and bus/train tracking powered by the underlying `routes.csv`. | **CIE Milestone** |
| 🟡 *Planned* | Cloud Ticketing & Booking | Real-time seat allocation, digital ticketing workflows, and load-balancing schedules. | **SEE Milestone** |
| 🟡 *Planned* | GenAI Commuter Assistant | Automated AI chatbot handling smart route recommendations and alternate transit suggestions. | **SEE Milestone** |

---

## 🛠️ Project Architecture & Structure

```text
FocusFlowPro/
│
├── app.py              # Main application logic and dashboard controller execution
├── requirements.txt    # Python environments and application dependencies
├── routes.csv          # Local database mapping transit routes, capacities, and occupancy data
└── templates/          # Frontend layout matrices (HTML/CSS components for graphs and alerts)

# Navigate to the project directory
cd FocusFlowPro

# Step: Install all required backend dependency libraries
pip install -r requirements.txt

python app.py
