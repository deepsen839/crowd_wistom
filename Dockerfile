FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    git \
    curl \
    nodejs \
    npm \
    cron \
    && rm -rf /var/lib/apt/lists/*

# -------------------------
# Install Hermes
# -------------------------
RUN git clone https://github.com/NousResearch/hermes-agent.git /root/.hermes/hermes-agent

WORKDIR /root/.hermes/hermes-agent

RUN python -m venv venv

RUN . venv/bin/activate && \
    pip install --upgrade pip && \
    pip install -e .

RUN npm install
RUN npx playwright install --with-deps

# Add Hermes to PATH
ENV PATH="/root/.hermes/hermes-agent/venv/bin:$PATH"

# -------------------------
# Your App
# -------------------------
WORKDIR /workspace

COPY .env /workspace/.env
COPY skills /workspace/skills
COPY app /workspace/app
COPY scheduler /workspace/scheduler
COPY hermes /workspace/hermes
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    celery \
    redis \
    requests \
    python-dotenv \
    groq
ENV PYTHONPATH="/workspace"
RUN chmod +x /workspace/scheduler/scheduler.sh
CMD ["bash", "/workspace/hermes/entrypoint.sh"]