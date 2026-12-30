"""FastAPI calculator application with exception handling."""

import math
from typing import Any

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
def calculate(operation: str, a: Any, b: Any):
    """Perform a calculation using exception handling."""

    function = OPERATIONS.get(operation.lower())

    if function is None:
        raise HTTPException(status_code=404, detail="Unsupported operation.")

    try:
        # Convert inputs into float
        a = float(a)
        b = float(b)

        # Perform calculation
        result = function(a, b)

        # Detect floating-point overflow
        if not math.isfinite(result):
            raise OverflowError("Calculation result is too large.")

    except ZeroDivisionError as exc:
        raise HTTPException(
            status_code=400, detail=f"ZeroDivisionError: {exc}"
        ) from exc

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=f"ValueError: {exc}") from exc

    except TypeError as exc:
        raise HTTPException(status_code=400, detail=f"TypeError: {exc}") from exc

    except OverflowError as exc:
        raise HTTPException(status_code=400, detail=f"OverflowError: {exc}") from exc

    else:
        return {
            "app": "app1",
            "operation": operation.lower(),
            "a": a,
            "b": b,
            "result": result,
            "message": "Calculation successful",
        }

    finally:
        print("App1: Calculation request completed")
