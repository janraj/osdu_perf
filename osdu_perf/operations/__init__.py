# osdu_perf/operations/__init__.py
"""Operations for OSDU Performance Testing Framework"""

from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .azure_test_operation import AzureLoadTestRunner
    from .base_service import BaseService
    from .init_operation import InitRunner
    from .local_test_operation import LocalTestRunner
    from .service_orchestrator import ServiceOrchestrator

_LAZY_EXPORTS = {
    "BaseService": ("osdu_perf.operations.base_service", "BaseService"),
    "ServiceOrchestrator": ("osdu_perf.operations.service_orchestrator", "ServiceOrchestrator"),
    "AzureLoadTestRunner": ("osdu_perf.operations.azure_test_operation", "AzureLoadTestRunner"),
    "LocalTestRunner": ("osdu_perf.operations.local_test_operation", "LocalTestRunner"),
    "InitRunner": ("osdu_perf.operations.init_operation", "InitRunner"),
}

__all__ = [
    "BaseService",
    "ServiceOrchestrator",
    "AzureLoadTestRunner",
    "LocalTestRunner",
    "InitRunner"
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
