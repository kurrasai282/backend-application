"""FastAPI calculator application with exception handling."""

from fastapi import FastAPI, HTTPException

from calculator import add, subtract, multiply, divide, power

app = FastAPI(title="FastAPI App1", version="1.0.0")

OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
}


@app.get("/")
def home():
    """Return the welcome message."""
    return {"message": "Welcome to App1", "docs": "/docs", "port": 8003}


@app.get("/calculate/{operation}")
def calculate(operation: str, a: float, b: float):
    """Perform a calculation using exception handling."""

    function = OPERATIONS.get(operation.lower())

    if function is None:
        raise HTTPException(status_code=404, detail="Unsupported operation.")

    try:
        # Perform calculation
        result = function(a, b)

    except ValueError as exc:
        # Handle calculation errors
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    except OverflowError as exc:
        # Handle overflow errors
        raise HTTPException(
            status_code=400, detail="Calculation result is too large."
        ) from exc

    else:
        # Execute when no exception occurs
        return {
            "app": "app1",
            "operation": operation.lower(),
            "a": a,
            "b": b,
            "result": result,
            "message": "Calculation successful",
        }

    finally:
        # Always execute
        print("App1: Calculation request completed")
