from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_settings_response_200_settings_advance_notice import GetListingSettingsResponse200SettingsAdvanceNotice
  from ..models.get_listing_settings_response_200_settings_booking_window import GetListingSettingsResponse200SettingsBookingWindow
  from ..models.get_listing_settings_response_200_settings_preparation_time import GetListingSettingsResponse200SettingsPreparationTime





T = TypeVar("T", bound="GetListingSettingsResponse200Settings")



@_attrs_define
class GetListingSettingsResponse200Settings:
    """ The listing's own values — what a publish sends, and what a channel follows unless it has its own value.

        Attributes:
            advance_notice (GetListingSettingsResponse200SettingsAdvanceNotice | Unset):
            booking_window (GetListingSettingsResponse200SettingsBookingWindow | Unset):
            preparation_time (GetListingSettingsResponse200SettingsPreparationTime | Unset):
     """

    advance_notice: GetListingSettingsResponse200SettingsAdvanceNotice | Unset = UNSET
    booking_window: GetListingSettingsResponse200SettingsBookingWindow | Unset = UNSET
    preparation_time: GetListingSettingsResponse200SettingsPreparationTime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_settings_response_200_settings_advance_notice import GetListingSettingsResponse200SettingsAdvanceNotice
        from ..models.get_listing_settings_response_200_settings_booking_window import GetListingSettingsResponse200SettingsBookingWindow
        from ..models.get_listing_settings_response_200_settings_preparation_time import GetListingSettingsResponse200SettingsPreparationTime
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
        from ..models.get_listing_settings_response_200_settings_advance_notice import GetListingSettingsResponse200SettingsAdvanceNotice
        from ..models.get_listing_settings_response_200_settings_booking_window import GetListingSettingsResponse200SettingsBookingWindow
        from ..models.get_listing_settings_response_200_settings_preparation_time import GetListingSettingsResponse200SettingsPreparationTime
        d = dict(src_dict)
        _advance_notice = d.pop("advanceNotice", UNSET)
        advance_notice: GetListingSettingsResponse200SettingsAdvanceNotice | Unset
        if isinstance(_advance_notice,  Unset):
            advance_notice = UNSET
        else:
            advance_notice = GetListingSettingsResponse200SettingsAdvanceNotice.from_dict(_advance_notice)




        _booking_window = d.pop("bookingWindow", UNSET)
        booking_window: GetListingSettingsResponse200SettingsBookingWindow | Unset
        if isinstance(_booking_window,  Unset):
            booking_window = UNSET
        else:
            booking_window = GetListingSettingsResponse200SettingsBookingWindow.from_dict(_booking_window)




        _preparation_time = d.pop("preparationTime", UNSET)
        preparation_time: GetListingSettingsResponse200SettingsPreparationTime | Unset
        if isinstance(_preparation_time,  Unset):
            preparation_time = UNSET
        else:
            preparation_time = GetListingSettingsResponse200SettingsPreparationTime.from_dict(_preparation_time)




        get_listing_settings_response_200_settings = cls(
            advance_notice=advance_notice,
            booking_window=booking_window,
            preparation_time=preparation_time,
        )


        get_listing_settings_response_200_settings.additional_properties = d
        return get_listing_settings_response_200_settings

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
