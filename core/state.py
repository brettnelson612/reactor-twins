from dataclasses import dataclass, field
from typing import Optional
from enum import Enum


class SimulationStatus(Enum):
    INITIALIZING = "initializing"
    RUNNING = "running"
    CONVERGED = "converged"
    MAX_ITERATIONS_REACHED = "max_iterations_reached"
    FAILED = "failed"


@dataclass
class BaseSimulationState:
    status: SimulationStatus
    iteration: int = 0
    error: Optional[str] = None
