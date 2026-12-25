from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_settings_response_200_channels_airbnb import GetListingSettingsResponse200ChannelsAirbnb
  from ..models.get_listing_settings_response_200_channels_booking import GetListingSettingsResponse200ChannelsBooking
  from ..models.get_listing_settings_response_200_channels_expedia import GetListingSettingsResponse200ChannelsExpedia
  from ..models.get_listing_settings_response_200_channels_vrbo import GetListingSettingsResponse200ChannelsVrbo





T = TypeVar("T", bound="GetListingSettingsResponse200Channels")



@_attrs_define
class GetListingSettingsResponse200Channels:
    """ One entry per connected channel: each setting's effective value and where it comes from.

        Attributes:
            airbnb (GetListingSettingsResponse200ChannelsAirbnb | Unset):
            booking (GetListingSettingsResponse200ChannelsBooking | Unset):
            vrbo (GetListingSettingsResponse200ChannelsVrbo | Unset):
            expedia (GetListingSettingsResponse200ChannelsExpedia | Unset):
     """

    airbnb: GetListingSettingsResponse200ChannelsAirbnb | Unset = UNSET
    booking: GetListingSettingsResponse200ChannelsBooking | Unset = UNSET
    vrbo: GetListingSettingsResponse200ChannelsVrbo | Unset = UNSET
    expedia: GetListingSettingsResponse200ChannelsExpedia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_settings_response_200_channels_airbnb import GetListingSettingsResponse200ChannelsAirbnb
        from ..models.get_listing_settings_response_200_channels_booking import GetListingSettingsResponse200ChannelsBooking
        from ..models.get_listing_settings_response_200_channels_expedia import GetListingSettingsResponse200ChannelsExpedia
        from ..models.get_listing_settings_response_200_channels_vrbo import GetListingSettingsResponse200ChannelsVrbo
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
        from ..models.get_listing_settings_response_200_channels_airbnb import GetListingSettingsResponse200ChannelsAirbnb
        from ..models.get_listing_settings_response_200_channels_booking import GetListingSettingsResponse200ChannelsBooking
        from ..models.get_listing_settings_response_200_channels_expedia import GetListingSettingsResponse200ChannelsExpedia
        from ..models.get_listing_settings_response_200_channels_vrbo import GetListingSettingsResponse200ChannelsVrbo
        d = dict(src_dict)
        _airbnb = d.pop("airbnb", UNSET)
        airbnb: GetListingSettingsResponse200ChannelsAirbnb | Unset
        if isinstance(_airbnb,  Unset):
            airbnb = UNSET
        else:
            airbnb = GetListingSettingsResponse200ChannelsAirbnb.from_dict(_airbnb)




        _booking = d.pop("booking", UNSET)
        booking: GetListingSettingsResponse200ChannelsBooking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = GetListingSettingsResponse200ChannelsBooking.from_dict(_booking)




        _vrbo = d.pop("vrbo", UNSET)
        vrbo: GetListingSettingsResponse200ChannelsVrbo | Unset
        if isinstance(_vrbo,  Unset):
            vrbo = UNSET
        else:
            vrbo = GetListingSettingsResponse200ChannelsVrbo.from_dict(_vrbo)




        _expedia = d.pop("expedia", UNSET)
        expedia: GetListingSettingsResponse200ChannelsExpedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = GetListingSettingsResponse200ChannelsExpedia.from_dict(_expedia)




        get_listing_settings_response_200_channels = cls(
            airbnb=airbnb,
            booking=booking,
            vrbo=vrbo,
            expedia=expedia,
        )


        get_listing_settings_response_200_channels.additional_properties = d
        return get_listing_settings_response_200_channels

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
