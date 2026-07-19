FROM python:3.11-slim

# tectonic (LaTeX) is needed for resume/compile_latex.py. Installed here so
# the container doesn't depend on host LaTeX setup.
RUN apt-get update && apt-get install -y --no-install-recommends \
        curl ca-certificates \
    && curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh \
    && mv tectonic /usr/local/bin/tectonic \
    && apt-get purge -y curl && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .
RUN pip install --no-cache-dir .

# config/config.yaml and .env are expected to be mounted at runtime
# (see Makefile's docker-run target) — neither is baked into the image.

ENTRYPOINT ["python", "orchestrator.py"]
