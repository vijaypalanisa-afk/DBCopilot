# DBCopilot 🤖
### AI-Powered Database Control Plane

> Manage your entire database fleet through
> natural language conversation.
> No more Excel inventories. No more individual SSH sessions.

![DBCopilot UI](docs/screenshots/ui.png)

---

## Problem

Every DBA team managing 100+ database servers faces the same pain:
- Excel spreadsheets to track server inventory
- Individual SSH logins just to check versions
- No single view across Postgres and MariaDB
- Night patching = logging into servers manually
- Audit season = days gathering compliance data

At scale — I've seen this across environments managing **4,000+ database servers.**

## Solution

DBCopilot is an AI-powered database control plane
that replaces manual fleet management with
natural language conversation.

**Ask your database fleet anything:**
```
"How many Postgres servers do I have?"
→ "4 servers: pg-primary (Tier-1, EDB 15.16),
   pg-replica-01/02/03 (Tier-3, EDB 15.17)"

"Patch pg-primary now"
→ "Blocked. pg-primary is Tier-1.
   Please submit a CAB request."

"Which servers need version upgrades?"
→ "pg-replica-03 running PG 13.23,
   others on EDB 15.17. Recommend upgrade."
```

---

## Architecture
```
Natural Language Question
        ↓
Chatbot Web UI (dark theme)
        ↓
FastAPI REST Backend
   ├── Queries Inventory DB (EDB PostgreSQL)
   └── Sends data + question to Groq AI
        ↓
Groq AI (Llama 3.3-70B)
   └── Returns human readable answer
        ↓
Ansible Discovery Engine
   └── Auto-syncs fleet every 30 mins
```

## Security — Tier Classification

| Tier | Servers | Automation |
|------|---------|------------|
| Tier-1 | Production Primary |  Blocked — CAB required |
| Tier-2 | Production Secondary |  Approval required |
| Tier-3 | UAT / Replicas |  Full automation allowed |

---

## Tech Stack

- **Database:** EDB PostgreSQL 15
- **Automation:** Ansible
- **Backend:** Python · FastAPI · REST API
- **AI:** Groq API · Llama 3.3-70B
- **Frontend:** HTML · CSS · JavaScript
- **OS:** Rocky Linux / RHEL
- **Infra:** VirtualBox VMs

---

## Quick Start

### Prerequisites
- Python 3.9+
- Ansible 2.14+
- EDB PostgreSQL 15
- Groq API key (free at groq.com)

### Setup
```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/dbcopilot.git
cd dbcopilot

# 2. Install Python dependencies
pip3 install fastapi uvicorn psycopg2-binary groq aiofiles

# 3. Configure settings
cp dbcopilot-api/config.example.py \
   dbcopilot-api/config.py
# Edit config.py with your settings

# 4. Set up inventory database
psql -U enterprisedb -d edb -p 5444 \
  -f dbcopilot-ansible/inventory/schema.sql

# 5. Run Ansible discovery
ansible-playbook \
  dbcopilot-ansible/playbooks/discover_all.yml \
  -i dbcopilot-ansible/inventory/hosts

# 6. Start FastAPI
cd dbcopilot-api
python3 -m uvicorn main:app \
  --host 0.0.0.0 --port 8000

# 7. Open UI
# http://YOUR_SERVER_IP:8000/ui
```

---

## Project Structure
```
dbcopilot/
├── dbcopilot-api/          ← FastAPI backend
│   ├── main.py
│   ├── config.example.py
│   ├── routers/
│   │   ├── inventory.py
│   │   └── chat.py
│   ├── services/
│   │   ├── db_service.py
│   │   └── openai_service.py
│   └── frontend/
│       └── index.html
│
├── dbcopilot-ansible/      ← Ansible layer
│   ├── inventory/
│   │   ├── hosts
│   │   └── schema.sql
│   └── playbooks/
│       └── discover_all.yml
│
└── docs/
    └── screenshots/
```

---

## Roadmap

- [ ] Azure OpenAI integration
- [ ] Ansible playbook execution via chat
- [ ] MariaDB fleet support
- [ ] pgvector semantic search
- [ ] Slack bot interface
- [ ] CAB request workflow automation

---

## Author

Built by a Database Platform Engineer
with experience managing enterprise Oracle
and PostgreSQL fleets at scale in Singapore's
financial services sector.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://www.linkedin.com/in/vijay-palani-a75732172?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3BPmyQjPApTJeTWjKjr5sNdg%3D%3D)
