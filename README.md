# Five FastAPI apps with one shared Python package

This project contains five independent FastAPI applications (`app1` to `app5`) and one reusable calculator package. Each app gets its **own virtual environment** on your computer. The virtual environments are created by the setup script and are intentionally not included in the ZIP.

## 1. Requirements
- Windows 10/11
- Python 3.9 or newer
- Python launcher (`py`) available in PowerShell

Check Python:
```powershell
py --version
```

## 2. Extract the ZIP
Extract the ZIP file. Open the extracted `fastapi_five_apps_shared_package` folder in VS Code.

## 3. Create all five virtual environments
Open the VS Code terminal and select PowerShell. Run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\setup_envs.ps1
```
The script creates `.venv` inside each app folder and installs FastAPI, Uvicorn, Requests, Pydantic, and the common package into each environment.

## 4. Run each application
Open a separate terminal for each app. From the project root, run:

App 1:
```powershell
.\apps\app1\.venv\Scripts\Activate.ps1
cd apps/app1
uvicorn main:app --reload --port 8001
```

App 2: use `.\apps\app2\.venv\Scripts\Activate.ps1`, then `cd apps/app2` and run `uvicorn main:app --reload --port 8002`.

App 3: use `.\apps\app3\.venv\Scripts\Activate.ps1`, then `cd apps/app3` and run `uvicorn main:app --reload --port 8003`.

App 4: use `.\apps\app4\.venv\Scripts\Activate.ps1`, then `cd apps/app4` and run `uvicorn main:app --reload --port 8004`.

App 5: use `.\apps\app5\.venv\Scripts\Activate.ps1`, then `cd apps/app5` and run `uvicorn main:app --reload --port 8005`.

Open the Swagger page for each running app:
- http://127.0.0.1:8001/docs
- http://127.0.0.1:8002/docs
- http://127.0.0.1:8003/docs
- http://127.0.0.1:8004/docs
- http://127.0.0.1:8005/docs

## 5. Test an endpoint
For example, open:
`http://127.0.0.1:8001/calculate/add?a=5&b=2`

Expected response:
```json
{"app":"app1","operation":"add","a":5.0,"b":2.0,"result":7.0}
```

Supported operations: `add`, `subtract`, `multiply`, `divide`, and `power`.

## 6. Important notes
- Each app has an independent `.venv`; installing a package in one environment does not install it in the others.
- All five environments install the same local shared package in editable mode (`pip install -e`). If you edit `common_calculator/calculator/operations.py`, all apps use the updated code without reinstalling.
- To stop a server, press `Ctrl+C` in its terminal.
