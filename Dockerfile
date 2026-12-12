FROM python:3.12-alpine
LABEL org.opencontainers.image.source="https://github.com/bailey3039/csv-cleaner-toolkit"
LABEL org.opencontainers.image.description="CSV Cleaner lite (free): trim, dedupe, drop empty rows, lowercase emails. Full toolkit $19: https://payhip.com/b/QKy7D?utm_campaign=ghcr_csv"
COPY lite/csv-cleaner-lite.py /usr/local/bin/csv-cleaner
RUN chmod +x /usr/local/bin/csv-cleaner
WORKDIR /work
ENTRYPOINT ["python3", "/usr/local/bin/csv-cleaner"]
CMD ["--help"]
