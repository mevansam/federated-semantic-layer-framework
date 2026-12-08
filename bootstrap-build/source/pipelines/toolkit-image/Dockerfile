FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/workspace/source/apps/cli:/workspace/source/libs \
    PATH="/workspace/source/apps/cli/bin:${PATH}"

RUN apt-get update && apt-get install -y --no-install-recommends \
      openjdk-17-jre-headless \
      git \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
      rdflib==7.1.3 \
      pyshacl==0.30.0 \
      owlrl==7.1.2 \
      pyoxigraph==0.4.7 \
      PyYAML==6.0.2 \
      pytest==8.3.5 \
      sqlglot==26.11.1 \
      graphql-core==3.2.6 \
      protobuf==5.29.3 \
      tree-sitter==0.24.0 \
      detect-secrets==1.5.0

WORKDIR /workspace
