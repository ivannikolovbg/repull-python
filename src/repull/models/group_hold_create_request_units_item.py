from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="GroupHoldCreateRequestUnitsItem")



@_attrs_define
class GroupHoldCreateRequestUnitsItem:
    """ 
        Attributes:
            listing_id (int):  Example: 30908.
            quantity (int):  Example: 5.
            start_date (datetime.date | Unset): Narrow this line (within the hold's dates).
            end_date (datetime.date | Unset):
     """

    listing_id: int
    quantity: int
    start_date: datetime.date | Unset = UNSET
    end_date: datetime.date | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        quantity = self.quantity

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "listingId": listing_id,
            "quantity": quantity,
        })
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        quantity = d.pop("quantity")

        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = isoparse(_start_date).date()




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = isoparse(_end_date).date()




        group_hold_create_request_units_item = cls(
            listing_id=listing_id,
            quantity=quantity,
            start_date=start_date,
            end_date=end_date,
        )

        return group_hold_create_request_units_item

