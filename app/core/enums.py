from enum import Enum


class ProviderType(str, Enum):
    AI = "ai"
    JOB = "job"
    AUTOMATION = "automation"