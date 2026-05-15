from datetime import datetime, timedelta, timezone
from typing import Dict, List

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from pydantic import BaseModel, Field

SECRET = "change-me"
ALGO = "HS256"
TOKEN_MINUTES = 30

auth = OAuth2PasswordBearer(tokenUrl="/token")
app = FastAPI(title="AI Risk Intelligence API", version="0.1.0")


class ScoreRequest(BaseModel):
    entity_id: str
    ts: datetime
    features: Dict[str, float] = Field(default_factory=dict)


class ScoreResponse(BaseModel):
    entity_id: str
    risk_score: float
    anomaly_probability: float
    severity: str
    model_version: str


def create_token(sub: str) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_MINUTES)
    return jwt.encode({"sub": sub, "exp": exp}, SECRET, algorithm=ALGO)


def require_user(token: str = Depends(auth)) -> str:
    try:
      payload = jwt.decode(token, SECRET, algorithms=[ALGO])
      return str(payload["sub"])
    except (JWTError, KeyError) as exc:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") from exc


@app.post("/token")
def token(username: str = "analyst"):
    return {"access_token": create_token(username), "token_type": "bearer"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/risk/score", response_model=ScoreResponse)
def risk_score(req: ScoreRequest, user: str = Depends(require_user)):
    baseline = req.features.get("zscore", 0.0)
    lstm_score = req.features.get("lstm_recon_error", 0.0)
    risk = max(0.0, min(100.0, 50 + baseline * 10 + lstm_score * 20))
    sev = "low" if risk < 40 else "medium" if risk < 70 else "high"
    return ScoreResponse(
        entity_id=req.entity_id,
        risk_score=risk,
        anomaly_probability=min(1.0, risk / 100),
        severity=sev,
        model_version="hybrid-v1",
    )


@app.get("/risk/alerts")
def alerts(user: str = Depends(require_user)) -> List[dict]:
    return []
