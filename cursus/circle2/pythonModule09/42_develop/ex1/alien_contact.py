#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: pydantic 2.x（pip で venv に入れる）と標準ライブラリ
# @validator は古い書き方なので使わない。@model_validator を使う
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


# A: 列挙型にする
class ContactType(___A___):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    # B: 項目ごとの検証が全部終わった後に、モデル全体を検証するデコレータ
    ___B___
    def check_contact_rules(self) -> "AlienContact":
        # C: ID が "AC" で始まらないとき
        if ___C___:
            raise ValueError("Contact ID must start with 'AC'")
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if (
            self.contact_type == ContactType.TELEPATHIC
            # D: 目撃者が 3 人未満
            and ___D___
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) must include a message")
        # E: 最後に何を返す？（返し忘れるとどうなる？）
        return ___E___


def show_errors(error: ValidationError) -> None:
    for detail in error.errors():
        print(___F___)
        # F: メッセージから先頭の "Value error, " を取り除く


def show_contact(contact: AlienContact) -> None:
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.value}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    if contact.message_received is not None:
        print(f"Message: '{contact.message_received}'")


def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 38)
    contact = AlienContact.model_validate({
        "contact_id": "AC_2024_001",
        "timestamp": "2024-07-04T21:30:00",
        "location": "Area 51, Nevada",
        "contact_type": "radio",
        "signal_strength": 8.5,
        "duration_minutes": 45,
        "witness_count": 5,
        "message_received": "Greetings from Zeta Reticuli",
    })
    print("Valid contact report:")
    show_contact(contact)
    print("=" * 38)
    try:
        AlienContact.model_validate({
            "contact_id": "AC_2024_002",
            "timestamp": "2024-07-05T03:00:00",
            "location": "Roswell, New Mexico",
            "contact_type": "telepathic",
            "signal_strength": 4.0,
            "duration_minutes": 10,
            "witness_count": 1,
        })
    except ValidationError as e:
        print("Expected validation error:")
        show_errors(e)


if __name__ == "__main__":
    main()
