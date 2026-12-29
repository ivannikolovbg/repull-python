from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ReportGuestMisconductBookingGuestMisconductReportDamage")



@_attrs_define
class ReportGuestMisconductBookingGuestMisconductReportDamage:
    """ For the property-damage category: the damage, as the category's `additionalFields` describe it.

        Attributes:
            type_id (int): The damage type, a value from the category's `additionalFields`. Example: 2.
            cost (float): The cost of the damage, in the property's currency. Example: 120.5.
            unavailable (bool | Unset): `true` when the damage made the property unavailable to the next guests.
     """

    type_id: int
    cost: float
    unavailable: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        type_id = self.type_id

        cost = self.cost

        unavailable = self.unavailable


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "typeId": type_id,
            "cost": cost,
        })
        if unavailable is not UNSET:
            field_dict["unavailable"] = unavailable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_id = d.pop("typeId")

        cost = d.pop("cost")

        unavailable = d.pop("unavailable", UNSET)

        report_guest_misconduct_booking_guest_misconduct_report_damage = cls(
            type_id=type_id,
            cost=cost,
            unavailable=unavailable,
        )

        return report_guest_misconduct_booking_guest_misconduct_report_damage

