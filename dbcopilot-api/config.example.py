# =============================================
# DBCopilot Configuration Template
# Copy this to config.py and fill in values
# =============================================

# Inventory Database (EDB PostgreSQL)
DB_HOST     = "127.0.0.1"
DB_PORT     = 5444
DB_NAME     = "dbcopilot_inventory"
DB_USER     = "ansible_writer"
DB_PASSWORD = "XXXXXXXXXXXXXXXX"

# Groq AI Settings
GROQ_API_KEY = "gsk_****************************************"
GROQ_MODEL   = "llama-3.3-70b-versatile"

# Azure OpenAI (optional)
AZURE_OPENAI_KEY      = "your_azure_key_here"
AZURE_OPENAI_ENDPOINT = "your_azure_endpoint_here"
AZURE_OPENAI_MODEL    = "gpt-4"

# Ansible Settings
ANSIBLE_PLAYBOOK_PATH = "/ansible/playbooks"
ANSIBLE_INVENTORY     = "/ansible/inventory/hosts"

# App Settings
APP_HOST = "0.0.0.0"
APP_PORT = 8000
DEBUG    = True
