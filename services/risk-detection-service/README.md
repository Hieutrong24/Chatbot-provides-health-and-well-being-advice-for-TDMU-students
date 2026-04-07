# Risk Detection Service

Microservice FastAPI de phat hien noi dung nguy co trong chatbot ho tro suc khoe tinh than.

## Chay local

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

App mac dinh chay voi SQLite file `risk_detection.db` trong root service.

## API chinh

- `GET /api/v1/health`
- `POST /api/v1/screening`
- `GET /api/v1/incidents/{incident_id}`
- `POST /api/v1/escalation`

## Luu y hien tai

- Service nay chua tu tu kiem consent; nen duoc xac thuc o upstream service.
- Du lieu luu trong `risk_signals` da duoc mask email/so dien thoai o muc co ban.
- Khong su dung `Base.metadata.create_all()` trong runtime app; hay dung migration khi dua len moi truong that.
