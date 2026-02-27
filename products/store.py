from typing import Dict
from uuid import uuid4

products: Dict[str, dict] = {}


def generate_id() -> str:
    return str(uuid4())