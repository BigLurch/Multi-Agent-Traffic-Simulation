# core/models.py

from dataclasses import dataclass, field
from typing import Dict


# =========================
# Observation (Environment → Agent)
# =========================
@dataclass
class Observation:
    intersection_id: str
    queues: Dict[str, int]
    current_phase: str
    time_in_phase: int
    neighbor_data: Dict = field(default_factory=dict)


# =========================
# Action (Agent → Environment)
# =========================
@dataclass
class Action:
    intersection_id: str
    chosen_phase: str


# =========================
# Internal state of intersection
# =========================
@dataclass
class IntersectionState:
    intersection_id: str

    queues: Dict[str, int] = field(default_factory=lambda: {
        "N": 0,
        "S": 0,
        "E": 0,
        "W": 0
    })

    current_phase: str = "NS"
    time_in_phase: int = 0

    total_passed: int = 0