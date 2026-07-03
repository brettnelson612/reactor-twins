from core.stage import BaseStage


class Orchestrator:
    def __init__(
        self,
        stages: list[BaseStage],
        teardown_stage: BaseStage,
        max_iterations: int,
    ):
        pass
