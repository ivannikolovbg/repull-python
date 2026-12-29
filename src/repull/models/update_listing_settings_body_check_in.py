from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_body_check_in_end_type_1 import UpdateListingSettingsBodyCheckInEndType1
from ..models.update_listing_settings_body_check_in_start_type_1 import UpdateListingSettingsBodyCheckInStartType1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateListingSettingsBodyCheckIn")



@_attrs_define
class UpdateListingSettingsBodyCheckIn:
    """ Airbnb and Expedia: the check-in window, hours of the day (0-23), or `FLEXIBLE` (Airbnb only). `start` must be
    earlier than `end`. On Expedia it is the property's check-in time, shared by every unit.

        Attributes:
            start (int | Unset | UpdateListingSettingsBodyCheckInStartType1):
            end (int | Unset | UpdateListingSettingsBodyCheckInEndType1):
     """

    start: int | Unset | UpdateListingSettingsBodyCheckInStartType1 = UNSET
    end: int | Unset | UpdateListingSettingsBodyCheckInEndType1 = UNSET





    def to_dict(self) -> dict[str, Any]:
        start: int | str | Unset
        if isinstance(self.start, Unset):
            start = UNSET
        elif isinstance(self.start, UpdateListingSettingsBodyCheckInStartType1):
            start = self.start.value
        else:
            start = self.start

        end: int | str | Unset
        if isinstance(self.end, Unset):
            end = UNSET
        elif isinstance(self.end, UpdateListingSettingsBodyCheckInEndType1):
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
        def _parse_start(data: object) -> int | Unset | UpdateListingSettingsBodyCheckInStartType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_type_1 = UpdateListingSettingsBodyCheckInStartType1(data)



                return start_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | Unset | UpdateListingSettingsBodyCheckInStartType1, data)

        start = _parse_start(d.pop("start", UNSET))


        def _parse_end(data: object) -> int | Unset | UpdateListingSettingsBodyCheckInEndType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_type_1 = UpdateListingSettingsBodyCheckInEndType1(data)



                return end_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | Unset | UpdateListingSettingsBodyCheckInEndType1, data)

        end = _parse_end(d.pop("end", UNSET))


        update_listing_settings_body_check_in = cls(
            start=start,
            end=end,
        )

        return update_listing_settings_body_check_in

