from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_response_200_settings_type_0_channels_airbnb import UpdateListingSettingsResponse200SettingsType0ChannelsAirbnb
  from ..models.update_listing_settings_response_200_settings_type_0_channels_booking import UpdateListingSettingsResponse200SettingsType0ChannelsBooking
  from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia import UpdateListingSettingsResponse200SettingsType0ChannelsExpedia
  from ..models.update_listing_settings_response_200_settings_type_0_channels_vrbo import UpdateListingSettingsResponse200SettingsType0ChannelsVrbo





T = TypeVar("T", bound="UpdateListingSettingsResponse200SettingsType0Channels")



@_attrs_define
class UpdateListingSettingsResponse200SettingsType0Channels:
    """ One entry per connected channel: each setting's effective value and where it comes from.

        Attributes:
            airbnb (UpdateListingSettingsResponse200SettingsType0ChannelsAirbnb | Unset):
            booking (UpdateListingSettingsResponse200SettingsType0ChannelsBooking | Unset):
            vrbo (UpdateListingSettingsResponse200SettingsType0ChannelsVrbo | Unset):
            expedia (UpdateListingSettingsResponse200SettingsType0ChannelsExpedia | Unset):
     """

    airbnb: UpdateListingSettingsResponse200SettingsType0ChannelsAirbnb | Unset = UNSET
    booking: UpdateListingSettingsResponse200SettingsType0ChannelsBooking | Unset = UNSET
    vrbo: UpdateListingSettingsResponse200SettingsType0ChannelsVrbo | Unset = UNSET
    expedia: UpdateListingSettingsResponse200SettingsType0ChannelsExpedia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_200_settings_type_0_channels_airbnb import UpdateListingSettingsResponse200SettingsType0ChannelsAirbnb
        from ..models.update_listing_settings_response_200_settings_type_0_channels_booking import UpdateListingSettingsResponse200SettingsType0ChannelsBooking
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia import UpdateListingSettingsResponse200SettingsType0ChannelsExpedia
        from ..models.update_listing_settings_response_200_settings_type_0_channels_vrbo import UpdateListingSettingsResponse200SettingsType0ChannelsVrbo
        airbnb: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airbnb, Unset):
            airbnb = self.airbnb.to_dict()

        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()

        vrbo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vrbo, Unset):
            vrbo = self.vrbo.to_dict()

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb is not UNSET:
            field_dict["airbnb"] = airbnb
        if booking is not UNSET:
            field_dict["booking"] = booking
        if vrbo is not UNSET:
            field_dict["vrbo"] = vrbo
        if expedia is not UNSET:
            field_dict["expedia"] = expedia

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_response_200_settings_type_0_channels_airbnb import UpdateListingSettingsResponse200SettingsType0ChannelsAirbnb
        from ..models.update_listing_settings_response_200_settings_type_0_channels_booking import UpdateListingSettingsResponse200SettingsType0ChannelsBooking
        from ..models.update_listing_settings_response_200_settings_type_0_channels_expedia import UpdateListingSettingsResponse200SettingsType0ChannelsExpedia
        from ..models.update_listing_settings_response_200_settings_type_0_channels_vrbo import UpdateListingSettingsResponse200SettingsType0ChannelsVrbo
        d = dict(src_dict)
        _airbnb = d.pop("airbnb", UNSET)
        airbnb: UpdateListingSettingsResponse200SettingsType0ChannelsAirbnb | Unset
        if isinstance(_airbnb,  Unset):
            airbnb = UNSET
        else:
            airbnb = UpdateListingSettingsResponse200SettingsType0ChannelsAirbnb.from_dict(_airbnb)




        _booking = d.pop("booking", UNSET)
        booking: UpdateListingSettingsResponse200SettingsType0ChannelsBooking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = UpdateListingSettingsResponse200SettingsType0ChannelsBooking.from_dict(_booking)




        _vrbo = d.pop("vrbo", UNSET)
        vrbo: UpdateListingSettingsResponse200SettingsType0ChannelsVrbo | Unset
        if isinstance(_vrbo,  Unset):
            vrbo = UNSET
        else:
            vrbo = UpdateListingSettingsResponse200SettingsType0ChannelsVrbo.from_dict(_vrbo)




        _expedia = d.pop("expedia", UNSET)
        expedia: UpdateListingSettingsResponse200SettingsType0ChannelsExpedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = UpdateListingSettingsResponse200SettingsType0ChannelsExpedia.from_dict(_expedia)




        update_listing_settings_response_200_settings_type_0_channels = cls(
            airbnb=airbnb,
            booking=booking,
            vrbo=vrbo,
            expedia=expedia,
        )


        update_listing_settings_response_200_settings_type_0_channels.additional_properties = d
        return update_listing_settings_response_200_settings_type_0_channels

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
