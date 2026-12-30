from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_expedia_listing_booking_settings_body_cutoff_times_booking_cutoff_day import UpdateExpediaListingBookingSettingsBodyCutoffTimesBookingCutoffDay
from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateExpediaListingBookingSettingsBodyCutoffTimes")



@_attrs_define
class UpdateExpediaListingBookingSettingsBodyCutoffTimes:
    """ 
        Attributes:
            cancellation_time (str | Unset):  Example: 18:00.
            booking_cutoff_time (str | Unset): The same-day booking cut-off, "HH:MM". Deprecated alias of `sameDayCutoff` on
                `PATCH /v1/listings/{id}/settings`, which sets the same Partner Central cut-off and the Airbnb and Booking.com
                equivalents in one call. Still works. Example: 23:00.
            booking_cutoff_day (UpdateExpediaListingBookingSettingsBodyCutoffTimesBookingCutoffDay | Unset): `SameDay`
                (default) or `NextDay` (after midnight). Deprecated alias of `sameDayCutoff` on `PATCH
                /v1/listings/{id}/settings`, which sets the same Partner Central cut-off and the Airbnb and Booking.com
                equivalents in one call. Still works.
     """

    cancellation_time: str | Unset = UNSET
    booking_cutoff_time: str | Unset = UNSET
    booking_cutoff_day: UpdateExpediaListingBookingSettingsBodyCutoffTimesBookingCutoffDay | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        cancellation_time = self.cancellation_time

        booking_cutoff_time = self.booking_cutoff_time

        booking_cutoff_day: str | Unset = UNSET
        if not isinstance(self.booking_cutoff_day, Unset):
            booking_cutoff_day = self.booking_cutoff_day.value



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if cancellation_time is not UNSET:
            field_dict["cancellationTime"] = cancellation_time
        if booking_cutoff_time is not UNSET:
            field_dict["bookingCutoffTime"] = booking_cutoff_time
        if booking_cutoff_day is not UNSET:
            field_dict["bookingCutoffDay"] = booking_cutoff_day

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cancellation_time = d.pop("cancellationTime", UNSET)

        booking_cutoff_time = d.pop("bookingCutoffTime", UNSET)

        _booking_cutoff_day = d.pop("bookingCutoffDay", UNSET)
        booking_cutoff_day: UpdateExpediaListingBookingSettingsBodyCutoffTimesBookingCutoffDay | Unset
        if isinstance(_booking_cutoff_day,  Unset):
            booking_cutoff_day = UNSET
        else:
            booking_cutoff_day = UpdateExpediaListingBookingSettingsBodyCutoffTimesBookingCutoffDay(_booking_cutoff_day)




        update_expedia_listing_booking_settings_body_cutoff_times = cls(
            cancellation_time=cancellation_time,
            booking_cutoff_time=booking_cutoff_time,
            booking_cutoff_day=booking_cutoff_day,
        )

        return update_expedia_listing_booking_settings_body_cutoff_times

