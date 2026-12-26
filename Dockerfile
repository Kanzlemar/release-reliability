FROM python:3.12-slim
WORKDIR /app
COPY release_lab.py release_check.py LICENSE ./
USER 65532:65532
ENTRYPOINT ["python", "-B", "release_check.py"]
CMD ["--demo", "healthy"]
