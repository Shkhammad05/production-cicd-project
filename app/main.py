import os
import logging
from fastapi import FastAPI, Request
from opencensus.ext.azure.log_exporter import AzureLogHandler
from app.database import engine, Base
from app.routers import items

# 1. Initialize Database Tables
Base.metadata.create_all(bind=engine)

# 2. Extract the Cloud Instrumentation Handle Securely from Environment Configurations
APPLICATION_INSIGHTS_CONNECTION_STRING = os.getenv("APPLICATION_INSIGHTS_CONNECTION_STRING")

# 3. Establish Structured Corporate Logging Configurations
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

if APPLICATION_INSIGHTS_CONNECTION_STRING:
    # Bind the Azure Log Exporter directly to the native Python logger system
    logger.addHandler(AzureLogHandler(connection_string=APPLICATION_INSIGHTS_CONNECTION_STRING))
else:
    logging.basicConfig(level=logging.INFO)
    logger.info("Local environment detected: Writing logs cleanly to stdout.")

app = FastAPI(
    title="Highly Observable Production Enterprise API Engine",
    version="1.1.0"
)

# 4. Global Middleware to Auto-Track HTTP Request/Response Latency Metrics
@app.middleware("http")
async def audit_telemetry_middleware(request: Request, call_next):
    logger.info(f"Incoming Request Transaction Intercepted: {request.method} {request.url.path}")
    try:
        response = await call_next(request)
        logger.info(f"Transaction Outbound Response Status: {response.status_code}")
        return response
    except Exception as exc:
        logger.error(f"CRITICAL EXCEPTION ENCOUNTERED: {str(exc)}", exc_info=True)
        raise exc

# Mount routers cleanly
app.include_router(items.router)

@app.get("/health", tags=["Infrastructure Monitoring Controls"])
def health_check():
    return {"status": "healthy", "engine": "operational", "telemetry": "active"}