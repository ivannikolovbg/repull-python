from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_body_channels_booking_check_in_type_0_end_type_1 import UpdateListingSettingsBodyChannelsBookingCheckInType0EndType1
from ..models.update_listing_settings_body_channels_booking_check_in_type_0_start_type_1 import UpdateListingSettingsBodyChannelsBookingCheckInType0StartType1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateListingSettingsBodyChannelsBookingCheckInType0")



@_attrs_define
class UpdateListingSettingsBodyChannelsBookingCheckInType0:
    """ Airbnb and Expedia: the check-in window, hours of the day (0-23), or `FLEXIBLE` (Airbnb only). `start` must be
    earlier than `end`. On Expedia it is the property's check-in time, shared by every unit.

        Attributes:
            start (int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0StartType1):
            end (int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0EndType1):
     """

    start: int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0StartType1 = UNSET
    end: int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0EndType1 = UNSET





    def to_dict(self) -> dict[str, Any]:
        start: int | str | Unset
        if isinstance(self.start, Unset):
            start = UNSET
        elif isinstance(self.start, UpdateListingSettingsBodyChannelsBookingCheckInType0StartType1):
            start = self.start.value
        else:
            start = self.start

        end: int | str | Unset
        if isinstance(self.end, Unset):
            end = UNSET
        elif isinstance(self.end, UpdateListingSettingsBodyChannelsBookingCheckInType0EndType1):
            end = self.end.value
        else:
            end = self.end


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_start(data: object) -> int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0StartType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_type_1 = UpdateListingSettingsBodyChannelsBookingCheckInType0StartType1(data)



                return start_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0StartType1, data)

        start = _parse_start(d.pop("start", UNSET))


        def _parse_end(data: object) -> int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0EndType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_type_1 = UpdateListingSettingsBodyChannelsBookingCheckInType0EndType1(data)



                return end_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | Unset | UpdateListingSettingsBodyChannelsBookingCheckInType0EndType1, data)

        end = _parse_end(d.pop("end", UNSET))


        update_listing_settings_body_channels_booking_check_in_type_0 = cls(
            start=start,
            end=end,
        )

        return update_listing_settings_body_channels_booking_check_in_type_0

