from dataclasses import dataclass
@dataclass(frozen=True)
class Decision:
    allowed:bool
    reason:str
class Policy:
    def check_path(self,path):
        parts=[x.casefold() for x in path.replace("\\","/").split("/") if x]
        if "agents.md" in parts: return Decision(False,"Protected AGENTS.md requires explicit authorization.")
        if path.startswith(("/","\\\\")) or (len(path)>1 and path[1]==":"): return Decision(False,"Absolute host paths are outside project-scoped policy.")
        return Decision(True,"Relative path; host Agent permissions still apply.")
    def check_action(self,description,approved=False):
        risky=("sudo","runas","format ","diskpart","rm -rf","shutdown","production deploy")
        if any(x in description.casefold() for x in risky) and not approved: return Decision(False,"High-impact action requires explicit approval.")
        return Decision(True,"No blocked high-impact pattern detected.")
