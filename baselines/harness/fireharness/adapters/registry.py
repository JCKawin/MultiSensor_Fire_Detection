"""Map a catalog id such as ``S3.A1a`` to the class that implements it."""

from __future__ import annotations

_REGISTRY: dict[str, type] = {}


def register(system_id: str):
    """Decorator. The id must match a row in systems/CATALOG.md."""

    def _wrap(cls):
        if system_id in _REGISTRY:
            raise ValueError(f"{system_id} is already registered")
        _REGISTRY[system_id] = cls
        cls.catalog_id = system_id
        return cls

    return _wrap


def get(system_id: str) -> type:
    try:
        return _REGISTRY[system_id]
    except KeyError as exc:
        raise KeyError(
            f"no adapter registered for {system_id}. known: {available()}"
        ) from exc


def available() -> list[str]:
    return sorted(_REGISTRY)
