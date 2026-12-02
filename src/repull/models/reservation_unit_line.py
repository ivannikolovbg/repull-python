from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ReservationUnitLine")



@_attrs_define
class ReservationUnitLine:
    """ 
        Attributes:
            listing_id (int): The listing (room type). Example: 30908.
            quantity (int | Unset): How many units of it. Must be 1 with `unitId`. Default: 1. Example: 2.
            unit_id (str | Unset): Book this unit (`GET /v1/listings/{id}/units` → `id`); otherwise the PMS assigns units.
                Example: 679315-4.
            adults (int | Unset): Adults in EACH unit of the line. Example: 2.
            children (int | Unset): Children in EACH unit of the line.
     """

    listing_id: int
    quantity: int | Unset = 1
    unit_id: str | Unset = UNSET
    adults: int | Unset = UNSET
    children: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        quantity = self.quantity

        unit_id = self.unit_id

        adults = self.adults

        children = self.children


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "listingId": listing_id,
        })
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_id is not UNSET:
            field_dict["unitId"] = unit_id
        if adults is not UNSET:
            field_dict["adults"] = adults
        if children is not UNSET:
            field_dict["children"] = children

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        quantity = d.pop("quantity", UNSET)

        unit_id = d.pop("unitId", UNSET)

        adults = d.pop("adults", UNSET)

        children = d.pop("children", UNSET)

        reservation_unit_line = cls(
            listing_id=listing_id,
            quantity=quantity,
            unit_id=unit_id,
            adults=adults,
            children=children,
        )

        return reservation_unit_line

