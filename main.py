from typing import TYPE_CHECKING

from fearModule import FearClient, Module

if TYPE_CHECKING:
    from handlers import find

from .handlers import find  # ty: ignore[import-not-found]


class PPHelper(Module):
    name: str = "Pickup Point Helper"
    version: str = "1.0.3"
    author: str = "Keva1z"

    def __init__(self, client: FearClient) -> None:
        super().__init__(client)

    def on_load(self) -> None:
        self.add_commands([find.command, find.max_command])

    def on_unload(self) -> None:
        pass
