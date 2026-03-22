# =============================================
# DBCopilot Configuration
# All settings in one place
# =============================================

# Inventory Database (EDB on ansible-server)
DB_HOST     = "127.0.0.1"
DB_PORT     = 5444
DB_NAME     = "dbcopilot_inventory"
DB_USER     = "ansible_writer"
DB_PASSWORD = "dbcopilot123"

# Azure OpenAI (fill in after Azure setup)
AZURE_OPENAI_KEY      = "your-azure-openai-key"
AZURE_OPENAI_ENDPOINT = "your-azure-openai-endpoint"
AZURE_OPENAI_MODEL    = "gpt-4"

# Ansible settings
ANSIBLE_PLAYBOOK_PATH = "/ansible/playbooks"
ANSIBLE_INVENTORY     = "/ansible/inventory/hosts"

# App settings
APP_HOST = "0.0.0.0"
APP_PORT = 8000
DEBUG    = True
