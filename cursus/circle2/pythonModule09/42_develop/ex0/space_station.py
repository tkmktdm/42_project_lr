#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: pydantic 2.x（pip で venv に入れる）と標準ライブラリ
# @validator は古い書き方なので使わない。@model_validator を使う
from datetime import datetime

from pydantic import BaseModel, Field, ValidationError


# A: Pydantic のモデルにする
class SpaceStation(___A___):
    station_id: str = ___B___
    # B: 文字列の長さを 3〜10 に制限する
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = ___C___
    # C: 1 以上 20 以下（ge / le）
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: ___D___
    # D: 日時の型。文字列 "2024-01-15T10:30:00" を渡すとどうなる？
    is_operational: bool = True
    notes: ___E___ = Field(default=None, max_length=200)
    # E: 省略できる文字列の型


def show_station(station: SpaceStation) -> None:
    status = "Operational" if station.is_operational else "Under maintenance"
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print(f"Status: {status}")


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 40)
    station = SpaceStation.___F___({
    # F: dict からモデルを作って検証するクラスメソッド
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2024-01-15T10:30:00",
    })
    print("Valid station created:")
    show_station(station)
    print("=" * 40)
    try:
        SpaceStation.model_validate({
            "station_id": "ISS002",
            "name": "Overcrowded Station",
            "crew_size": 25,
            "power_level": 50.0,
            "oxygen_level": 50.0,
            "last_maintenance": "2024-01-15T10:30:00",
        })
    # G: 検証に失敗したときの例外
    except ___G___ as e:
        print("Expected validation error:")
        # H: エラーの一覧（1件ずつ dict になっている）
        for error in ___H___:
            print(error["msg"])


if __name__ == "__main__":
    main()
