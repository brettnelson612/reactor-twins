from abc import ABC, abstractmethod
from core.state import BaseSimulationState


class BaseStage(ABC):
    @abstractmethod
    def execute(self, state: BaseSimulationState) -> None:
        pass
