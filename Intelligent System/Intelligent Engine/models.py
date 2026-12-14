from dataclasses import dataclass,field
from enum import Enum
from uuid import uuid4
ENGINEER_ROLES=("AI-ML Engineer","Architecture Engineer","Backend Engineer","Blockchain Engineer","Cross-Platform Engineer","Database Engineer","DevOps Engineer","Digital Twin Engineer","Frontend Engineer","Geospatial Systems Engineer","Governance Engineer","Knowledge Engineer","Networking Engineer","Observability Engineer","Performance Engineer","Privacy Engineer","Quantum Computing Engineer","Release Engineer","Reliability Engineer","Robotics Engineer","Security Engineer","Sustaining Engineer","UI-UX Engineer","QA Automation Engineer","QA Testing Engineer")
QA_ROLES=("QA Automation Engineer","QA Testing Engineer")
class TaskStatus(str,Enum): PREPARED="PREPARED";ASSESSING="ASSESSING";PLANNED="PLANNED";EXECUTING="EXECUTING";QA="QA";PASS="PASS";FAIL="FAIL";BLOCKED="BLOCKED"
@dataclass(frozen=True)
class TaskRequest:
 prompt:str;workspace:str;constraints:tuple=();acceptance_criteria:tuple=();task_id:str=field(default_factory=lambda:"IS-"+uuid4().hex[:12].upper())
 def __post_init__(self):
  if not self.prompt.strip() or not self.workspace.strip():raise ValueError("Prompt and workspace are required.")
@dataclass
class EngineerAssessment:
 role:str;outcome:str;summary:str;actions:list=field(default_factory=list);dependencies:list=field(default_factory=list);risks:list=field(default_factory=list);evidence:list=field(default_factory=list)
@dataclass
class WorkItem:
 item_id:str;owner:str;description:str;depends_on:list=field(default_factory=list);acceptance_criteria:list=field(default_factory=list)
@dataclass
class TaskResult:
 task_id:str;status:TaskStatus;assessments:list=field(default_factory=list);plan:list=field(default_factory=list);execution:list=field(default_factory=list);qa:list=field(default_factory=list);events:list=field(default_factory=list);blockers:list=field(default_factory=list);summary:str=""
