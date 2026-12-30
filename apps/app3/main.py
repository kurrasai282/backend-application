"""FastAPI calculator application for App3."""

from fastapi import FastAPI, HTTPException

from calculator import add, subtract, multiply, divide, power

app = FastAPI(title="FastAPI App3", version="1.0.0")


OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
}


@app.get("/")
def home():
    return {"message": "Welcome to App3", "docs": "/docs", "port": 8011}


@app.get("/calculate/{operation}")
def calculate(operation: str, a: float, b: float):

    function = OPERATIONS.get(operation.lower())

    if function is None:
        raise HTTPException(status_code=404, detail="Unsupported operation.")

    try:
        result = function(a, b)

    except ZeroDivisionError as exc:
        raise HTTPException(
            status_code=400, detail="Division by zero is not allowed."
        ) from exc

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=f"ValueError: {exc}") from exc

    except TypeError as exc:
        raise HTTPException(status_code=400, detail=f"TypeError: {exc}") from exc

    except OverflowError as exc:
        raise HTTPException(
            status_code=400,
            detail=f"OverflowError: Calculation result is too large. {exc}",
        ) from exc

    else:
        return {
            "app": "app3",
            "operation": operation.lower(),
            "a": a,
            "b": b,
            "result": result,
            "message": "Calculation successful",
        }

    finally:
        print("App3: Calculation request completed")
