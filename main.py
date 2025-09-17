from llm.deepseek import DeepSeek
from llm.doubao import Doubao
from fastapi import FastAPI, BackgroundTasks
from typing import Literal

app = FastAPI(title="Chat Slide", description="A simple chat application")

providers = {
    "deepseek": DeepSeek(),
    "doubao": Doubao(),
}


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Chat Slide API is running",
        "available_services": list(providers.keys()),
        "endpoints": {
            "query": "/query",
            "query_specific": "/query/{service}",
            "health": "/health"
        }
    }

@app.get("/query")
async def query(query: str, service: Literal["deepseek", "doubao"]):
    try:
        if not query.strip():
            return {"error": "Query cannot be empty"}
            
        if service not in providers:
            return {"error": f"Service {service} not found. Available services: {list(providers.keys())}"}
            
        response = await providers[service].generate_response(query)
        return response
        
    except Exception as e:
        return {
            "error": f"An error occurred while processing your request: {str(e)}",
            "service": service
        }

@app.get("/health")
async def health():
    try:
        # Check if all providers are initialized
        for service, provider in providers.items():
            if not provider:
                return {
                    "status": "degraded",
                    "message": f"Provider {service} is not properly initialized"
                }
        return {
            "status": "healthy",
            "message": "Chat Slide API is running",
            "active_providers": list(providers.keys())
        }
    except Exception as e:
        return {
            "status": "error", 
            "message": f"Health check failed: {str(e)}"
        }


import time
def heavy_task(data):
    print(f"Processing {data}")

@app.post("/process")
async def process(data: str, background_tasks: BackgroundTasks):
    start_time = time.time()
    # Add multiple background tasks for testing
    for i in range(100):
        background_tasks.add_task(heavy_task, f"{data}_{i}")
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")
    return {"message": "100 tasks accepted", "time": end_time - start_time}

@app.post("/process_sync")
def process(data: str, background_tasks: BackgroundTasks):
    start_time = time.time()
    # Add multiple background tasks for testing
    for i in range(100):
        background_tasks.add_task(heavy_task, f"{data}_{i}")
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")
    return {"message": "100 tasks accepted", "time": end_time - start_time}



# import asyncio
# import httpx
# import requests


# @app.post("/process_async_proper")
# async def process_async_proper(data: str):
#     start_time = time.time()
    
#     # This would be much faster with async
#     async with httpx.AsyncClient() as client:
#         tasks = []
#         for i in range(10):
#             task = client.post("http://0.0.0.0:8080/v1/webhook/spencer-form", json={})
#             tasks.append(task)
        
#         # All requests happen concurrently
#         responses = await asyncio.gather(*tasks)
    
#     end_time = time.time()
#     return {"message": f"Processed {len(responses)} requests", "time": end_time - start_time}

# @app.post("/process_sync_proper") 
# def process_sync_proper(data: str):
#     start_time = time.time()
    
#     # This would be much slower - each request waits for the previous one
#     responses = []
#     for i in range(10):
#         response = requests.post("http://0.0.0.0:8080/v1/webhook/spencer-form", json={})
#         responses.append(response)
    
#     end_time = time.time()
#     return {"message": f"Processed {len(responses)} requests", "time": end_time - start_time}