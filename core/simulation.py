from abc import ABC, abstractmethod

from core.simulation import BaseSimulation


# in simulation.py
class BaseSimulation(ABC):
    @abstractmethod
    def run():
        pass

    @abstractmethod
    def pause():
        pass

    @abstractmethod
    def teardown():
        pass
