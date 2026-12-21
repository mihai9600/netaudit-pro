from pydantic import BaseModel

class Finding(BaseModel):
    rule_id: str
    object_name: str
    severity: str
    line_number: int | None = None
    evidence: str | None = None
