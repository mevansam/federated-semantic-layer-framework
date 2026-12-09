FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/workspace/source/apps/cli:/workspace/source/libs \
    PATH="/workspace/source/apps/cli/bin:/usr/local/bin:${PATH}"

RUN apt-get update && apt-get install -y --no-install-recommends \
      openjdk-17-jre-headless \
      git \
      protobuf-compiler \
      curl \
      ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
      rdflib==7.1.3 \
      pyshacl==0.30.0 \
      owlrl==7.1.2 \
      pyoxigraph==0.3.22 \
      morph-kgc==2.10.0 \
      PyYAML==6.0.2 \
      pytest==8.3.5 \
      sqlglot==26.11.1 \
      graphql-core==3.2.6 \
      protobuf==5.29.3 \
      tree-sitter==0.24.0 \
      tree-sitter-java==0.23.5 \
      tree-sitter-javascript==0.23.1 \
      tree-sitter-typescript==0.23.2 \
      detect-secrets==1.5.0

RUN mkdir -p /opt/toolkit/lib \
    && curl -fsSL -o /opt/toolkit/lib/robot.jar \
      "https://github.com/ontodev/robot/releases/download/v1.9.7/robot.jar" \
    && curl -fsSL -o /opt/toolkit/lib/feel-engine-1.18.1.jar \
      "https://repo1.maven.org/maven2/org/camunda/feel/feel-engine/1.18.1/feel-engine-1.18.1.jar" \
    && curl -fsSL -o /opt/toolkit/lib/camunda-engine-dmn-7.22.0.jar \
      "https://repo1.maven.org/maven2/org/camunda/bpm/dmn/camunda-engine-dmn/7.22.0/camunda-engine-dmn-7.22.0.jar" \
    && printf '#!/bin/sh\nexec java -jar /opt/toolkit/lib/robot.jar "$@"\n' > /usr/local/bin/robot \
    && chmod +x /usr/local/bin/robot

WORKDIR /workspace
