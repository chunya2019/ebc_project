# models.py

from pydantic import BaseModel, Field
from typing import List, Literal
from datetime import datetime

class MeasurementPeriod(BaseModel):
    start_time: datetime
    end_time: datetime

class StateTransition(BaseModel):
    from_state: str
    to_state: str
    trigger_condition: str
    transition_time: datetime

class EquipmentEnergyReport(BaseModel):
    equipment_id: str
    energy_type: Literal["electricity", "thermal", "compressed_air", "fuel"]
    consumption: float
    unit: Literal["kWh", "MJ", "Nm3", "L"]
    state: Literal["on", "off", "standby"]
    measurement_period: MeasurementPeriod
    timestamp: datetime
    state_transitions: List[StateTransition] = Field(default_factory=list)
