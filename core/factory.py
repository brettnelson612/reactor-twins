# import the interface library, ABC
from abc import ABC, abstractmethod

from core.simulation import BaseSimulation


class NostosSimulation:
    pass


# set up a basic interface for a base factory class other factories will inherit from
class BaseSimulationFactory(ABC):
    @abstractmethod
    def build(self, *args, **kwargs) -> BaseSimulation:
        pass
