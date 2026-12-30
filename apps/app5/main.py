"""FastAPI calculator application for App5."""

from fastapi import FastAPI, HTTPException
from fastapi.responses import Response

from calculator import add, subtract, multiply, divide, power

app = FastAPI(title="FastAPI App5", version="1.0.0")


OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
}


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/")
def home():
    return {"message": "Welcome to App5", "docs": "/docs", "port": 8013}


@app.get("/calculate/{operation}")
def calculate(operation: str, a: str, b: str):

    function = OPERATIONS.get(operation.lower())

    if function is None:
        raise HTTPException(status_code=404, detail="Unsupported operation.")

    try:
        # Generate TypeError intentionally
        if operation.lower() == "add":
            result = a + int(b)  # type: ignore[operator]

        else:
            # Check whether inputs contain numbers only
            if not a.isdigit() or not b.isdigit():
                raise ValueError("Please enter numbers only.")

            # Convert string inputs into integers
            a_value = int(a)
            b_value = int(b)

            # Check negative power input
            if operation.lower() == "power" and a_value < 0:
                raise ValueError("Negative base is not allowed.")

            # Perform calculation
            result = function(a_value, b_value)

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
            status_code=400, detail="Calculation result is too large."
        ) from exc

    else:
        return {
            "app": "app5",
            "operation": operation.lower(),
            "a": a,
            "b": b,
            "result": result,
            "message": "Calculation successful",
        }

    finally:
        print("App5: Calculation request completed")
