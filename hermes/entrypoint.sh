#!/bin/bash

set -e

echo "🚀 Starting Hermes..."

# Activate Hermes environment
source /root/.hermes/hermes-agent/venv/bin/activate

# -------------------------
# ENV setup (no CLI setup!)
# -------------------------
export OPENROUTER_API_KEY=${OPENROUTER_API_KEY}
export GATEWAY_ALLOW_ALL_USERS=true
export PYTHONPATH="/workspace:$PYTHONPATH"
# -------------------------
# Load local skills
# -------------------------
echo "🛠 Loading local skills..."

mkdir -p ~/.hermes/skills

# Copy skills from workspace → Hermes directory
cp -r /workspace/skills/* ~/.hermes/skills/ 2>/dev/null || true

echo "📦 Skills available:"
ls ~/.hermes/skills || true

# -------------------------
# Start Hermes
# -------------------------
echo "🌐 Starting Hermes gateway..."
hermes gateway