from fastapi import FastAPI
import uvicorn

# OpenTelemetry Imports
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)

# 1. Set up OpenTelemetry a simple TracerProvider
# A TracerProvider is a factory for Tracers.
provider = TracerProvider()

# A ConsoleSpanExporter prints spans to the console.
# This is useful for debugging but not recommended for production.
console_exporter = ConsoleSpanExporter()

# A SimpleSpanProcessor is a simple processor that exports spans as they are ended.
# It's good for testing/debugging but may not be suitable for production.
processor = SimpleSpanProcessor(console_exporter)
provider.add_span_processor(processor)

# Sets the global TracerProvider.
trace.set_tracer_provider(provider)

# Create a FastAPI application instance
app = FastAPI()

# 3. Apply the FastAPI instrumentation to the app
# This will automatically trace incoming requests.
FastAPIInstrumentor.instrument_app(app)

# Define a simple root endpoint
@app.get("/")
def read_root():
    """A simple root endpoint that returns a welcome message."""
    return {"Hello": "World"}

# Define another endpoint to show tracing with parameters
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    """An endpoint that takes a path parameter and an optional query parameter."""
    return {"item_id": item_id, "q": q}

# A main block to run the Uvicorn server, making the file executable
if __name__ == "__main__":
    # To run this app: uvicorn filename:app --reload
    # Example: uvicorn main:app --reload
    uvicorn.run(app, host="0.0.0.0", port=8000)