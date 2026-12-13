"""System adapters. Each baseline registers an id from systems/CATALOG.md."""

from fireharness.adapters.registry import available, get, register

__all__ = ["available", "get", "register"]
