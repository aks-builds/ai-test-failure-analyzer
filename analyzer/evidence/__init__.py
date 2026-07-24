"""Evidence collectors: read git history, scan logs, scan config files, correlate."""

from .bundle import EvidenceBundle
from .collector import EvidenceCollector
from .collectors.ci_context_collector import CIContextCollector
from .collectors.config_collector import ConfigCollector
from .collectors.contract_diff_collector import ContractDiffCollector
from .collectors.dep_diff_collector import DepDiffCollector
from .collectors.flaky_history_collector import FlakyHistoryCollector
from .collectors.git_collector import GitCollector
from .collectors.log_collector import LogCollector
from .collectors.otel_collector import OtelCollector
from .config_scan import scan_config
from .correlator import cluster_failures, correlate
from .git_scan import scan_git_history
from .graph import EvidenceEdge, EvidenceGraph, EvidenceNode
from .log_scan import scan_logs
from .registry import EvidenceRegistry

# Module-level shared registry — pre-registered with the three core collectors
_REGISTRY = EvidenceRegistry()
_REGISTRY.register(GitCollector)
_REGISTRY.register(LogCollector)
_REGISTRY.register(ConfigCollector)
_REGISTRY.register(DepDiffCollector)
_REGISTRY.register(ContractDiffCollector)
_REGISTRY.register(CIContextCollector)
_REGISTRY.register(OtelCollector)
_REGISTRY.register(FlakyHistoryCollector)

__all__ = [
    "scan_config",
    "scan_git_history",
    "scan_logs",
    "correlate",
    "cluster_failures",
    "EvidenceBundle",
    "EvidenceCollector",
    "EvidenceEdge",
    "EvidenceGraph",
    "EvidenceNode",
    "EvidenceRegistry",
    "GitCollector",
    "LogCollector",
    "ConfigCollector",
    "DepDiffCollector",
    "ContractDiffCollector",
    "CIContextCollector",
    "OtelCollector",
    "FlakyHistoryCollector",
    "_REGISTRY",
]
