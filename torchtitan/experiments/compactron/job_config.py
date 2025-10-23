from typing import Literal
from dataclasses import dataclass, field


@dataclass
class CompactronConfig:
    enabled: bool = False


@dataclass
class ActivationCheckpoint:
    mode: Literal["selective", "full", "memory_budget", "attention", "none"] = "selective"


@dataclass
class JobConfig:
    activation_checkpoint: ActivationCheckpoint = field(
        default_factory=ActivationCheckpoint
    )
    compactron: CompactronConfig = field(default_factory=CompactronConfig)