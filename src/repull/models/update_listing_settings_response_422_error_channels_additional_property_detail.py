from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail")



@_attrs_define
class UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyDetail:
    """ Booking.com: `targets` — each Booking.com property and room the window was written to, with `pushed` and
    Booking.com's `reason` when refused — and the values sent (`minAdvanceRes`, `maxAdvanceRes`, e.g. `24H`, `360D`).
    Airbnb: `groups` written (`bookingSettings`, `availabilityRules`, `propertyAttributes`). Expedia: `propertyId`,
    `roomTypeId`, `propertyWide: true` and `unitListingIds` (every listing that shares the times), and the Partner
    Central `jobId`.

     """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        update_listing_settings_response_422_error_channels_additional_property_detail = cls(
        )


        update_listing_settings_response_422_error_channels_additional_property_detail.additional_properties = d
        return update_listing_settings_response_422_error_channels_additional_property_detail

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
