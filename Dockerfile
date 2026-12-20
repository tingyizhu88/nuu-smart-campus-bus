FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
COPY services services
COPY static static
COPY templates templates
COPY data data
RUN python -c "from app import app; c=app.test_client(); assert c.get('/healthz').json['status']=='ok' and c.get('/').status_code==200"
ENV HOME=/home/shuttle
RUN install -d -m 0700 -o 10001 -g 10001 "$HOME" "$HOME/.gunicorn"
USER 10001:10001
RUN python -c "import os, socket; path=os.path.expanduser('~/.gunicorn/test.ctl'); s=socket.socket(socket.AF_UNIX); s.bind(path); s.close(); os.unlink(path)"
CMD ["sh", "-c", "exec gunicorn app:app --bind 0.0.0.0:${PORT:-10000} --workers 2 --threads 4 --timeout 120"]
