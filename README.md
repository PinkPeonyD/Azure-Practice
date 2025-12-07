# Job Portal

```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi "uvicorn[standard]" sqlalchemy httpx pyodbc python-dotenv pydantic[email]
```
API:
```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```
```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/users/1
curl http://127.0.0.1:8000/employers/1
```