from dataclasses import dataclass


@dataclass
class HybridScore:
    statistical_score: float
    lstm_score: float
    risk_score: float


class HybridAnomalyModel:
    def __init__(self, stat_weight: float = 0.45, lstm_weight: float = 0.55):
        self.stat_weight = stat_weight
        self.lstm_weight = lstm_weight

    def infer(self, zscore: float, lstm_recon_error: float) -> HybridScore:
        stat = min(1.0, abs(zscore) / 5.0)
        lstm = min(1.0, lstm_recon_error)
        risk = (self.stat_weight * stat + self.lstm_weight * lstm) * 100.0
        return HybridScore(statistical_score=stat, lstm_score=lstm, risk_score=risk)
