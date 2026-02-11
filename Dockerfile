FROM python:3.12-slim

WORKDIR /app

COPY requirements_tool.txt .

RUN pip install --no-cache-dir -r requirements_tool.txt

COPY tool.py index.html ./

EXPOSE 8000

CMD ["python", "tool.py"]
