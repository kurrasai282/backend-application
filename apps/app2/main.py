
"""FastAPI calculator application for App2."""

from fastapi import FastAPI, HTTPException
from calculator import add, subtract, multiply, divide, power

app = FastAPI(title="FastAPI App2", version="1.0.0")

OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
}


@app.get("/")
def home():
    return {
        "message": "Welcome to App2",
        "docs": "/docs",
        "port": 8002
    }


@app.get("/calculate/{operation}")
def calculate(operation: str, a: float, b: float):

    function = OPERATIONS.get(operation.lower())

    if function is None:
        raise HTTPException(
            status_code=404,
            detail="Unsupported operation."
        )

    try:
        result = function(a, b)

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc

    except OverflowError as exc:
        raise HTTPException(
            status_code=400,
            detail="Calculation result is too large."
        ) from exc

    else:
        return {
            "app": "app2",
            "operation": operation.lower(),
            "a": a,
            "b": b,
            "result": result,
            "message": "Calculation successful"
        }

    finally:
        print("App2: Calculation request completed")
