# Chat Slide API

A simple chat application that provides a unified interface to multiple LLM providers.

## Features

- Multiple LLM providers support (DeepSeek, Doubao)
- RESTful API endpoints
- Markdown formatted responses

## Setup and Installation

### Prerequisites

- Python 3.8+
- Poetry (recommended for dependency management)

### Installation

1. Clone the repository:



# create virtual environment
python -m venv .venv
 
# activate environment
source ./.venv/Scripts/activate (window)
source ./.venv/bin/activate (macos)

# install dependencies
pip install -r requirements.txt

# start application
uvicorn main:app --port=8080 --reload



# To support higher concurrency (100+ requests), you need architectural changes.
## 1. Async Processing

Use async def with FastAPI to handle non-blocking I/O.

For heavy tasks, move them to background workers using Celery or RQ with Redis.

Example: API receives the request → pushes task to a queue → immediately returns 202 Accepted → worker processes task.

## 2. Horizontal Scaling

Run multiple API instances using Gunicorn or Uvicorn workers.


## 3. Queue-Based Processing

For burst traffic, add message queues like RabbitMQ or Kafka.
Flow:
Client → API Gateway → Queue → Worker → Database.