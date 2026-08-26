"""
OSDU Performance Testing Framework - Core Library
"""

from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .locust_integration.user import PerformanceUser
    from .operations.auth import AzureTokenManager
    from .operations.base_service import BaseService
    from .operations.init_operation import InitRunner
    from .operations.input_handler import InputHandler
    from .operations.service_orchestrator import ServiceOrchestrator
    from .utils.environment import detect_environment


__version__ = "1.0.54"
__author__ = "Janraj CJ"
__email__ = "janrajcj@microsoft.com"

_LAZY_EXPORTS = {
    "InitRunner": ("osdu_perf.operations.init_operation", "InitRunner"),
    "BaseService": ("osdu_perf.operations.base_service", "BaseService"),
    "ServiceOrchestrator": ("osdu_perf.operations.service_orchestrator", "ServiceOrchestrator"),
    "InputHandler": ("osdu_perf.operations.input_handler", "InputHandler"),
    "AzureTokenManager": ("osdu_perf.operations.auth", "AzureTokenManager"),
    "PerformanceUser": ("osdu_perf.locust_integration.user", "PerformanceUser"),
    "detect_environment": ("osdu_perf.utils.environment", "detect_environment"),
}

__all__ = [
    "InitRunner",
    "BaseService",
    "ServiceOrchestrator", 
    "InputHandler",
    "AzureTokenManager",
    "PerformanceUser",
    "detect_environment"
]


def __getattr__(name):
    try:
        module_name, attribute_name = _LAZY_EXPORTS[name]
    except KeyError as exc:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from exc

    value = getattr(import_module(module_name), attribute_name)
    globals()[name] = value
    return value


def __dir__():
    return sorted(set(globals()) | set(__all__))
