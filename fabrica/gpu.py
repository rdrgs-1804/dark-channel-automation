"""Uma geração por vez."""

from __future__ import annotations

import os
import time
from pathlib import Path


class TravaGpu:
    def __init__(self, caminho: Path, espera: float = 0.2, limite: float = 3600) -> None:
        self.caminho = caminho
        self.espera = espera
        self.limite = limite
        self._fd: int | None = None

    def __enter__(self) -> "TravaGpu":
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        inicio = time.monotonic()
        while True:
            try:
                self._fd = os.open(self.caminho, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(self._fd, str(os.getpid()).encode())
                return self
            except FileExistsError:
                if time.monotonic() - inicio > self.limite:
                    raise TimeoutError("a GPU continua ocupada")
                time.sleep(self.espera)

    def __exit__(self, *_) -> None:
        if self._fd is not None:
            os.close(self._fd)
            self._fd = None
        if self.caminho.exists():
            self.caminho.unlink()
