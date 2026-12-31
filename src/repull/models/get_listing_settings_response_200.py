from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_settings_response_200_connected_channels_item import GetListingSettingsResponse200ConnectedChannelsItem
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_settings_response_200_channels import GetListingSettingsResponse200Channels
  from ..models.get_listing_settings_response_200_settings import GetListingSettingsResponse200Settings





T = TypeVar("T", bound="GetListingSettingsResponse200")



@_attrs_define
class GetListingSettingsResponse200:
    """ 
        Example:
            {'listingId': '12345', 'connectedChannels': ['booking'], 'settings': {'advanceNotice': {'hours': 13},
                'bookingWindow': {'days': None, 'unlimited': None}, 'preparationTime': {'nights': None}}, 'channels':
                {'booking': {'advanceNotice': {'supported': True, 'value': {'hours': 24}, 'source': 'channel'}, 'bookingWindow':
                {'supported': True, 'value': None, 'source': 'channel_default'}, 'instantBook': {'supported': False, 'value':
                None, 'source': None, 'reason': 'Booking.com has no request-to-book mode: every Booking.com booking is
                instant.', 'fix': 'Leave `instantBook` out for Booking.com, or send it as `channels.airbnb.instantBook` to
                change Airbnb only.'}, 'lastPushedAt': '2026-12-25T17:02:11.000Z', 'lastPushError': None}}}

        Attributes:
            listing_id (str):  Example: 12345.
            connected_channels (list[GetListingSettingsResponse200ConnectedChannelsItem]):
            settings (GetListingSettingsResponse200Settings): The listing's own values — what a publish sends, and what a
                channel follows unless it has its own value.
            channels (GetListingSettingsResponse200Channels): One entry per connected channel: each setting's effective
                value and where it comes from.
     """

    listing_id: str
    connected_channels: list[GetListingSettingsResponse200ConnectedChannelsItem]
    settings: GetListingSettingsResponse200Settings
    channels: GetListingSettingsResponse200Channels
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_settings_response_200_channels import GetListingSettingsResponse200Channels
        from ..models.get_listing_settings_response_200_settings import GetListingSettingsResponse200Settings
        listing_id = self.listing_id

        connected_channels = []
        for connected_channels_item_data in self.connected_channels:
            connected_channels_item = connected_channels_item_data.value
            connected_channels.append(connected_channels_item)



        settings = self.settings.to_dict()

        channels = self.channels.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "connectedChannels": connected_channels,
            "settings": settings,
            "channels": channels,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_settings_response_200_channels import GetListingSettingsResponse200Channels
        from ..models.get_listing_settings_response_200_settings import GetListingSettingsResponse200Settings
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        connected_channels = []
        _connected_channels = d.pop("connectedChannels")
        for connected_channels_item_data in (_connected_channels):
            connected_channels_item = GetListingSettingsResponse200ConnectedChannelsItem(connected_channels_item_data)



            connected_channels.append(connected_channels_item)


        settings = GetListingSettingsResponse200Settings.from_dict(d.pop("settings"))




        channels = GetListingSettingsResponse200Channels.from_dict(d.pop("channels"))




        get_listing_settings_response_200 = cls(
            listing_id=listing_id,
            connected_channels=connected_channels,
            settings=settings,
            channels=channels,
        )


        get_listing_settings_response_200.additional_properties = d
        return get_listing_settings_response_200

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
