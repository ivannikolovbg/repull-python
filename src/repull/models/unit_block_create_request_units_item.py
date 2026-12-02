from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UnitBlockCreateRequestUnitsItem")



@_attrs_define
class UnitBlockCreateRequestUnitsItem:
    """ 
        Attributes:
            listing_id (int):  Example: 30908.
            unit_id (str):  Example: 679314-2.
     """

    listing_id: int
    unit_id: str





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        unit_id = self.unit_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "listingId": listing_id,
            "unitId": unit_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        unit_id = d.pop("unitId")

        unit_block_create_request_units_item = cls(
            listing_id=listing_id,
            unit_id=unit_id,
        )

        return unit_block_create_request_units_item

