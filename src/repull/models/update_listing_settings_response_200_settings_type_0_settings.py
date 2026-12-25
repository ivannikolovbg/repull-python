from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_response_200_settings_type_0_settings_advance_notice import UpdateListingSettingsResponse200SettingsType0SettingsAdvanceNotice
  from ..models.update_listing_settings_response_200_settings_type_0_settings_booking_window import UpdateListingSettingsResponse200SettingsType0SettingsBookingWindow
  from ..models.update_listing_settings_response_200_settings_type_0_settings_preparation_time import UpdateListingSettingsResponse200SettingsType0SettingsPreparationTime





T = TypeVar("T", bound="UpdateListingSettingsResponse200SettingsType0Settings")



@_attrs_define
class UpdateListingSettingsResponse200SettingsType0Settings:
    """ The listing's own values — what a publish sends, and what a channel follows unless it has its own value.

        Attributes:
            advance_notice (UpdateListingSettingsResponse200SettingsType0SettingsAdvanceNotice | Unset):
            booking_window (UpdateListingSettingsResponse200SettingsType0SettingsBookingWindow | Unset):
            preparation_time (UpdateListingSettingsResponse200SettingsType0SettingsPreparationTime | Unset):
     """

    advance_notice: UpdateListingSettingsResponse200SettingsType0SettingsAdvanceNotice | Unset = UNSET
    booking_window: UpdateListingSettingsResponse200SettingsType0SettingsBookingWindow | Unset = UNSET
    preparation_time: UpdateListingSettingsResponse200SettingsType0SettingsPreparationTime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_200_settings_type_0_settings_advance_notice import UpdateListingSettingsResponse200SettingsType0SettingsAdvanceNotice
        from ..models.update_listing_settings_response_200_settings_type_0_settings_booking_window import UpdateListingSettingsResponse200SettingsType0SettingsBookingWindow
        from ..models.update_listing_settings_response_200_settings_type_0_settings_preparation_time import UpdateListingSettingsResponse200SettingsType0SettingsPreparationTime
        advance_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advance_notice, Unset):
            advance_notice = self.advance_notice.to_dict()

        booking_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking_window, Unset):
            booking_window = self.booking_window.to_dict()

        preparation_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.preparation_time, Unset):
            preparation_time = self.preparation_time.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if advance_notice is not UNSET:
            field_dict["advanceNotice"] = advance_notice
        if booking_window is not UNSET:
            field_dict["bookingWindow"] = booking_window
        if preparation_time is not UNSET:
            field_dict["preparationTime"] = preparation_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_response_200_settings_type_0_settings_advance_notice import UpdateListingSettingsResponse200SettingsType0SettingsAdvanceNotice
        from ..models.update_listing_settings_response_200_settings_type_0_settings_booking_window import UpdateListingSettingsResponse200SettingsType0SettingsBookingWindow
        from ..models.update_listing_settings_response_200_settings_type_0_settings_preparation_time import UpdateListingSettingsResponse200SettingsType0SettingsPreparationTime
        d = dict(src_dict)
        _advance_notice = d.pop("advanceNotice", UNSET)
        advance_notice: UpdateListingSettingsResponse200SettingsType0SettingsAdvanceNotice | Unset
        if isinstance(_advance_notice,  Unset):
            advance_notice = UNSET
        else:
            advance_notice = UpdateListingSettingsResponse200SettingsType0SettingsAdvanceNotice.from_dict(_advance_notice)




        _booking_window = d.pop("bookingWindow", UNSET)
        booking_window: UpdateListingSettingsResponse200SettingsType0SettingsBookingWindow | Unset
        if isinstance(_booking_window,  Unset):
            booking_window = UNSET
        else:
            booking_window = UpdateListingSettingsResponse200SettingsType0SettingsBookingWindow.from_dict(_booking_window)




        _preparation_time = d.pop("preparationTime", UNSET)
        preparation_time: UpdateListingSettingsResponse200SettingsType0SettingsPreparationTime | Unset
        if isinstance(_preparation_time,  Unset):
            preparation_time = UNSET
        else:
            preparation_time = UpdateListingSettingsResponse200SettingsType0SettingsPreparationTime.from_dict(_preparation_time)




        update_listing_settings_response_200_settings_type_0_settings = cls(
            advance_notice=advance_notice,
            booking_window=booking_window,
            preparation_time=preparation_time,
        )


        update_listing_settings_response_200_settings_type_0_settings.additional_properties = d
        return update_listing_settings_response_200_settings_type_0_settings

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
