"""KAVP — Knowledgeable, Adaptive, Versatile, Privacy-Preserving Federated AI Framework.

Policy-aware, governance-aware, and context-aware federated AI research
framework providing typed policy graphs, constraint propagation, defeasible
conflict resolution, and audit-ready evidence logging.

Author: Sripada H. Ravindranath <https://srimzuphd.github.io>
ORCID: https://orcid.org/0009-0005-3250-5323
"""

from kavp._version import __version__

__author__ = "Sripada H. Ravindranath"
__email__ = "mzu250004272@mzu.edu.in"

from kavp.core.policy_ingestion import PolicyIngestion, SamplePolicies
from kavp.core.parser import PolicyParser, ParsedPolicy
from kavp.core.graph_builder import GraphBuilder, PolicyGraph
from kavp.core.constraint_engine import ConstraintPropagation, NodeProfile
from kavp.core.orchestrator import FederatedOrchestrator, DemoNodeFactory
from kavp.core.audit_logger import AuditLogger

__all__ = [
    "__version__",
    "__author__",
    "__email__",
    "PolicyIngestion",
    "SamplePolicies",
    "PolicyParser",
    "ParsedPolicy",
    "GraphBuilder",
    "PolicyGraph",
    "ConstraintPropagation",
    "NodeProfile",
    "FederatedOrchestrator",
    "DemoNodeFactory",
    "AuditLogger",
]
