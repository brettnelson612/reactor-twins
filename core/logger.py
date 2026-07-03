import logging
import sys
from pathlib import Path
from datetime import datetime


class Logger:
    _instance = None

    @classmethod
    def initialize(cls, output_dir: str, run_id: str) -> "Logger":
        if cls._instance is not None:
            raise RuntimeError("Logger already initialized.")
        cls._instance = super().__new__(cls)
        cls._instance._setup(output_dir, run_id)
        return cls._instance

    @classmethod
    def get(cls) -> "Logger":
        if cls._instance is None:
            raise RuntimeError(
                "Logger not yet initialized. Call Logger.initialize() first."
            )
        return cls._instance

    @classmethod
    def reset(cls) -> None:
        """Reset the singleton instance. For use in tests only."""
        cls._instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def _setup(self, output_dir: str, run_id: str) -> None:
        """Set up the logger."""
        self.run_id = run_id
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        log_filename = f"run_{run_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        log_path = self.output_dir / log_filename

        self._logger = logging.getLogger("reactor-twins")
        self._logger.setLevel(logging.DEBUG)

        # stdout handler — INFO and above
        stdout_handler = logging.StreamHandler(sys.stdout)
        stdout_handler.setLevel(logging.INFO)
        stdout_handler.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))

        # file handler — DEBUG and above
        file_handler = logging.FileHandler(log_path)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(
            logging.Formatter(
                "%(asctime)s [%(levelname)s] %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
        )

        self._logger.addHandler(stdout_handler)
        self._logger.addHandler(file_handler)

    def info(self, message: str) -> None:
        self._logger.info(message)

    def debug(self, message: str) -> None:
        self._logger.debug(message)

    def warning(self, message: str) -> None:
        self._logger.warning(message)

    def error(self, message: str) -> None:
        self._logger.error(message)

    def critical(self, message: str) -> None:
        self._logger.critical(message)
