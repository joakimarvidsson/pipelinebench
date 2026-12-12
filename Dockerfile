FROM python:3.13-slim
COPY evaluator.txt /tmp/evaluator.txt
RUN pip install --no-cache-dir -r /tmp/evaluator.txt
ENV OPENBLAS_NUM_THREADS=1 POLARS_MAX_THREADS=2 PYTHONDONTWRITEBYTECODE=1
USER 65534:65534
WORKDIR /task
CMD ["python","-m","pytest","-q","-p","no:cacheprovider","tests"]
