from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_body_channels_booking_same_day_cutoff_type_0_day import UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day
from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0")



@_attrs_define
class UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0:
    """ The same-day booking cut-off: guests can book a stay starting today until this time. **Expedia**: Partner Central's
    same-day booking cut-off (any minute, `same_day` or `next_day`; the property's, shared by every unit). **Airbnb**:
    its advance notice, whole hours counted back from midnight ending the check-in day (`20:00` = 4 hours; `next_day`
    only as midnight). **Booking.com**: the minimum advance reservation, counted back from 24:00 of the stay date
    (`20:00` = `4H`; whole hours). On Airbnb and Booking.com it is the same setting as `advanceNotice`, so sending both
    for one channel refuses `sameDayCutoff` there (`conflicting_settings`). A value a channel cannot hold is refused for
    that channel (`value_not_supported`), never rounded. On Booking.com the cut-off is written as ONE minimum advance
    reservation to every rate plan sold on the room (derived rates follow their parent), replacing any per-rate values
    set in the Extranet. A top-level `sameDayCutoff` replaces a longer advance notice on Airbnb and Booking.com: a
    listing with 48 hours of notice gets 4 hours from `{"time": "20:00"}`, and its same-day bookings open; send it as
    `channels.expedia.sameDayCutoff` to change Expedia only. Vrbo: not supported yet.

        Attributes:
            time (str): The last time a same-day booking is taken, "HH:MM" (24-hour), in the property's local time. Example:
                20:00.
            day (UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day | Unset): `same_day` — on the check-in day.
                `next_day` — in the early hours after it (e.g. `02:00` for late arrivals). Midnight ending the check-in day is
                `{"time": "00:00", "day": "next_day"}`; `{"time": "00:00", "day": "same_day"}` takes no same-day bookings.
                Default: UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day.SAME_DAY.
     """

    time: str
    day: UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day | Unset = UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day.SAME_DAY





    def to_dict(self) -> dict[str, Any]:
        time = self.time

        day: str | Unset = UNSET
        if not isinstance(self.day, Unset):
            day = self.day.value



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "time": time,
        })
        if day is not UNSET:
            field_dict["day"] = day

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = d.pop("time")

        _day = d.pop("day", UNSET)
        day: UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day | Unset
        if isinstance(_day,  Unset):
            day = UNSET
        else:
            day = UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day(_day)




        update_listing_settings_body_channels_booking_same_day_cutoff_type_0 = cls(
            time=time,
            day=day,
        )

        return update_listing_settings_body_channels_booking_same_day_cutoff_type_0

