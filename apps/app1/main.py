
"""FastAPI application for calculator operations in App1."""

from fastapi import FastAPI, HTTPException
from calculator import add, subtract, multiply, divide, power

app = FastAPI(title="FastAPI app1", version="1.0.0")

OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
}


@app.get("/")
def home():
    """Return the application welcome message and documentation URL."""
    return {"message": "Welcome to app1", "docs": "/docs", "port": 8009}


@app.get("/calculate/{operation}")
def calculate(operation: str, a: float, b: float):
    """Perform the requested calculator operation."""
    function = OPERATIONS.get(operation.lower())

    if function is None:
        raise HTTPException(
            status_code=404,
            detail="Unsupported operation. Use: add, subtract, multiply, divide, power",
        )

    try:
        result = function(a, b)
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc

    return {
        "app": "app1",
        "operation": operation.lower(),
        "a": a,
        "b": b,
        "result": result,
    }
