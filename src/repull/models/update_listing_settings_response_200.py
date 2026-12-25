from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_response_200_channels import UpdateListingSettingsResponse200Channels
  from ..models.update_listing_settings_response_200_listing import UpdateListingSettingsResponse200Listing
  from ..models.update_listing_settings_response_200_settings_type_0 import UpdateListingSettingsResponse200SettingsType0





T = TypeVar("T", bound="UpdateListingSettingsResponse200")



@_attrs_define
class UpdateListingSettingsResponse200:
    """ 
        Example:
            {'listingId': '43939', 'channels': {'booking': {'status': 'applied', 'applied': ['advanceNotice'], 'rejected':
                [], 'sent': {'advanceNotice': {'hours': 24}}, 'detail': {'targets': [{'hotelId': '17795747', 'roomId':
                '1779574701', 'rateId': '70596570', 'pushed': True}], 'minAdvanceRes': '24H', 'maxAdvanceRes': None}}},
                'listing': {'updated': ['advanceNotice']}}

        Attributes:
            listing_id (str):  Example: 43939.
            channels (UpdateListingSettingsResponse200Channels): One entry per channel the change was meant for.
            listing (UpdateListingSettingsResponse200Listing):
            settings (None | Unset | UpdateListingSettingsResponse200SettingsType0): The settings after the change, as `GET`
                returns them. Example: {'listingId': '43939', 'connectedChannels': ['booking'], 'settings': {'advanceNotice':
                {'hours': 13}, 'bookingWindow': {'days': None, 'unlimited': None}, 'preparationTime': {'nights': None}},
                'channels': {'booking': {'advanceNotice': {'supported': True, 'value': {'hours': 24}, 'source': 'channel'},
                'bookingWindow': {'supported': True, 'value': None, 'source': 'channel_default'}, 'instantBook': {'supported':
                False, 'value': None, 'source': None, 'reason': 'Booking.com has no request-to-book mode: every Booking.com
                booking is instant.', 'fix': 'Leave `instantBook` out for Booking.com, or send it as
                `channels.airbnb.instantBook` to change Airbnb only.'}, 'lastPushedAt': '2026-12-25T17:02:11.000Z',
                'lastPushError': None}}}.
     """

    listing_id: str
    channels: UpdateListingSettingsResponse200Channels
    listing: UpdateListingSettingsResponse200Listing
    settings: None | Unset | UpdateListingSettingsResponse200SettingsType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_200_channels import UpdateListingSettingsResponse200Channels
        from ..models.update_listing_settings_response_200_listing import UpdateListingSettingsResponse200Listing
        from ..models.update_listing_settings_response_200_settings_type_0 import UpdateListingSettingsResponse200SettingsType0
        listing_id = self.listing_id

        channels = self.channels.to_dict()

        listing = self.listing.to_dict()

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, UpdateListingSettingsResponse200SettingsType0):
            settings = self.settings.to_dict()
        else:
            settings = self.settings


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "channels": channels,
            "listing": listing,
        })
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_response_200_channels import UpdateListingSettingsResponse200Channels
        from ..models.update_listing_settings_response_200_listing import UpdateListingSettingsResponse200Listing
        from ..models.update_listing_settings_response_200_settings_type_0 import UpdateListingSettingsResponse200SettingsType0
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        channels = UpdateListingSettingsResponse200Channels.from_dict(d.pop("channels"))




        listing = UpdateListingSettingsResponse200Listing.from_dict(d.pop("listing"))




        def _parse_settings(data: object) -> None | Unset | UpdateListingSettingsResponse200SettingsType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_0 = UpdateListingSettingsResponse200SettingsType0.from_dict(data)



                return settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateListingSettingsResponse200SettingsType0, data)

        settings = _parse_settings(d.pop("settings", UNSET))


        update_listing_settings_response_200 = cls(
            listing_id=listing_id,
            channels=channels,
            listing=listing,
            settings=settings,
        )


        update_listing_settings_response_200.additional_properties = d
        return update_listing_settings_response_200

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
