from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_booking_settings_body_check_in_out import UpdateExpediaListingBookingSettingsBodyCheckInOut
  from ..models.update_expedia_listing_booking_settings_body_cutoff_times import UpdateExpediaListingBookingSettingsBodyCutoffTimes





T = TypeVar("T", bound="UpdateExpediaListingBookingSettingsBody")



@_attrs_define
class UpdateExpediaListingBookingSettingsBody:
    """ 
        Attributes:
            check_in_out (UpdateExpediaListingBookingSettingsBodyCheckInOut | Unset):
            cutoff_times (UpdateExpediaListingBookingSettingsBodyCutoffTimes | Unset):
     """

    check_in_out: UpdateExpediaListingBookingSettingsBodyCheckInOut | Unset = UNSET
    cutoff_times: UpdateExpediaListingBookingSettingsBodyCutoffTimes | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_booking_settings_body_check_in_out import UpdateExpediaListingBookingSettingsBodyCheckInOut
        from ..models.update_expedia_listing_booking_settings_body_cutoff_times import UpdateExpediaListingBookingSettingsBodyCutoffTimes
        check_in_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in_out, Unset):
            check_in_out = self.check_in_out.to_dict()

        cutoff_times: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cutoff_times, Unset):
            cutoff_times = self.cutoff_times.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if check_in_out is not UNSET:
            field_dict["checkInOut"] = check_in_out
        if cutoff_times is not UNSET:
            field_dict["cutoffTimes"] = cutoff_times

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_booking_settings_body_check_in_out import UpdateExpediaListingBookingSettingsBodyCheckInOut
        from ..models.update_expedia_listing_booking_settings_body_cutoff_times import UpdateExpediaListingBookingSettingsBodyCutoffTimes
        d = dict(src_dict)
        _check_in_out = d.pop("checkInOut", UNSET)
        check_in_out: UpdateExpediaListingBookingSettingsBodyCheckInOut | Unset
        if isinstance(_check_in_out,  Unset):
            check_in_out = UNSET
        else:
            check_in_out = UpdateExpediaListingBookingSettingsBodyCheckInOut.from_dict(_check_in_out)




        _cutoff_times = d.pop("cutoffTimes", UNSET)
        cutoff_times: UpdateExpediaListingBookingSettingsBodyCutoffTimes | Unset
        if isinstance(_cutoff_times,  Unset):
            cutoff_times = UNSET
        else:
            cutoff_times = UpdateExpediaListingBookingSettingsBodyCutoffTimes.from_dict(_cutoff_times)




        update_expedia_listing_booking_settings_body = cls(
            check_in_out=check_in_out,
            cutoff_times=cutoff_times,
        )


        update_expedia_listing_booking_settings_body.additional_properties = d
        return update_expedia_listing_booking_settings_body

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
