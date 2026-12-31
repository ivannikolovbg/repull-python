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






T = TypeVar("T", bound="ReservationUpdateRequest")



@_attrs_define
class ReservationUpdateRequest:
    """ At least one field is required. Guest identity, pricing, `status`, `platform` and notes are rejected by name — see
    the operation description for why each is excluded.

        Attributes:
            check_in (datetime.date | Unset):  Example: 2026-10-02.
            check_out (datetime.date | Unset):  Example: 2026-10-07.
            check_in_time (str | Unset):  Example: 16:00.
            check_out_time (str | Unset):  Example: 10:00.
            guest_count (int | Unset):  Example: 3.
            listing_id (int | Unset): Move the reservation to another property in this workspace. Combined with dates, it is
                applied as ONE move so the access code is re-issued once. Example: 98701.
            total (float | Unset): Booking.com stay change only: the new total for the whole stay, in the booking's
                currency, on a Booking.com booking that has checked in (with or without `checkOut`, and nothing else). Refused
                by name (`422 unsupported_field`) on any other reservation. Example: 410.
     """

    check_in: datetime.date | Unset = UNSET
    check_out: datetime.date | Unset = UNSET
    check_in_time: str | Unset = UNSET
    check_out_time: str | Unset = UNSET
    guest_count: int | Unset = UNSET
    listing_id: int | Unset = UNSET
    total: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        check_in: str | Unset = UNSET
        if not isinstance(self.check_in, Unset):
            check_in = self.check_in.isoformat()

        check_out: str | Unset = UNSET
        if not isinstance(self.check_out, Unset):
            check_out = self.check_out.isoformat()

        check_in_time = self.check_in_time

        check_out_time = self.check_out_time

        guest_count = self.guest_count

        listing_id = self.listing_id

        total = self.total


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if check_in is not UNSET:
            field_dict["checkIn"] = check_in
        if check_out is not UNSET:
            field_dict["checkOut"] = check_out
        if check_in_time is not UNSET:
            field_dict["checkInTime"] = check_in_time
        if check_out_time is not UNSET:
            field_dict["checkOutTime"] = check_out_time
        if guest_count is not UNSET:
            field_dict["guestCount"] = guest_count
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _check_in = d.pop("checkIn", UNSET)
        check_in: datetime.date | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = isoparse(_check_in).date()




        _check_out = d.pop("checkOut", UNSET)
        check_out: datetime.date | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = isoparse(_check_out).date()




        check_in_time = d.pop("checkInTime", UNSET)

        check_out_time = d.pop("checkOutTime", UNSET)

        guest_count = d.pop("guestCount", UNSET)

        listing_id = d.pop("listingId", UNSET)

        total = d.pop("total", UNSET)

        reservation_update_request = cls(
            check_in=check_in,
            check_out=check_out,
            check_in_time=check_in_time,
            check_out_time=check_out_time,
            guest_count=guest_count,
            listing_id=listing_id,
            total=total,
        )


        reservation_update_request.additional_properties = d
        return reservation_update_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
