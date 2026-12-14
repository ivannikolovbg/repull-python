from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReportNoShowBody")



@_attrs_define
class ReportNoShowBody:
    """ 
        Attributes:
            waive_fees (bool | Unset): Booking.com: waive the no-show fee for the guest. Default: False.
            rooms (list[str] | Unset): Booking.com: report only these rooms of a multi-room booking (Booking.com room
                reservation ids). Leave it out for the whole reservation. Example: ['4312338472001'].
     """

    waive_fees: bool | Unset = False
    rooms: list[str] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        waive_fees = self.waive_fees

        rooms: list[str] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = self.rooms




        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if waive_fees is not UNSET:
            field_dict["waiveFees"] = waive_fees
        if rooms is not UNSET:
            field_dict["rooms"] = rooms

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        waive_fees = d.pop("waiveFees", UNSET)

        rooms = cast(list[str], d.pop("rooms", UNSET))


        report_no_show_body = cls(
            waive_fees=waive_fees,
            rooms=rooms,
        )

        return report_no_show_body

