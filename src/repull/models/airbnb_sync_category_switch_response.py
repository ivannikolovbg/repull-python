from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_sync_category_switch_response_action import AirbnbSyncCategorySwitchResponseAction
from ..models.airbnb_sync_category_switch_response_channel import AirbnbSyncCategorySwitchResponseChannel
from ..models.airbnb_sync_category_switch_response_sync_category import AirbnbSyncCategorySwitchResponseSyncCategory
from typing import cast






T = TypeVar("T", bound="AirbnbSyncCategorySwitchResponse")



@_attrs_define
class AirbnbSyncCategorySwitchResponse:
    """ Result of `set_sync_category`. `syncCategory` is the value Airbnb reports after the switch, read back from Airbnb;
    it is also what `GET /v1/channels/airbnb/listings/{id}` returns from now on.

        Example:
            {'id': '98765', 'action': 'set_sync_category', 'channel': 'airbnb', 'airbnbConnectionId': '900',
                'airbnbListingId': '1234567890123456789', 'previousSyncCategory': 'none', 'syncCategory': 'sync_all',
                'verified': True, 'writable': True}

        Attributes:
            id (str): Repull listing id.
            action (AirbnbSyncCategorySwitchResponseAction):
            channel (AirbnbSyncCategorySwitchResponseChannel):
            airbnb_connection_id (str): The connection switched (`GET /v1/channels/airbnb/listings/{id}` row `id`).
            airbnb_listing_id (str): Airbnb's listing id.
            previous_sync_category (None | str): The category Repull held for the listing before the call: `sync_all`,
                `sync_rates_and_availability`, `none`, or null when never recorded.
            sync_category (AirbnbSyncCategorySwitchResponseSyncCategory): The category after the switch.
            verified (bool): True when `syncCategory` was read back from Airbnb after the write. `false` means the read-back
                could not run — Airbnb accepted the write, but it is unconfirmed. A read-back showing a different category is
                returned as `422 airbnb_rejected`, not as `verified: false`.
            writable (bool): Whether Repull sends writes for the listing in this category (always `true` for the two
                categories this action sets).
     """

    id: str
    action: AirbnbSyncCategorySwitchResponseAction
    channel: AirbnbSyncCategorySwitchResponseChannel
    airbnb_connection_id: str
    airbnb_listing_id: str
    previous_sync_category: None | str
    sync_category: AirbnbSyncCategorySwitchResponseSyncCategory
    verified: bool
    writable: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        action = self.action.value

        channel = self.channel.value

        airbnb_connection_id = self.airbnb_connection_id

        airbnb_listing_id = self.airbnb_listing_id

        previous_sync_category: None | str
        previous_sync_category = self.previous_sync_category

        sync_category = self.sync_category.value

        verified = self.verified

        writable = self.writable


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "action": action,
            "channel": channel,
            "airbnbConnectionId": airbnb_connection_id,
            "airbnbListingId": airbnb_listing_id,
            "previousSyncCategory": previous_sync_category,
            "syncCategory": sync_category,
            "verified": verified,
            "writable": writable,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        action = AirbnbSyncCategorySwitchResponseAction(d.pop("action"))




        channel = AirbnbSyncCategorySwitchResponseChannel(d.pop("channel"))




        airbnb_connection_id = d.pop("airbnbConnectionId")

        airbnb_listing_id = d.pop("airbnbListingId")

        def _parse_previous_sync_category(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_sync_category = _parse_previous_sync_category(d.pop("previousSyncCategory"))


        sync_category = AirbnbSyncCategorySwitchResponseSyncCategory(d.pop("syncCategory"))




        verified = d.pop("verified")

        writable = d.pop("writable")

        airbnb_sync_category_switch_response = cls(
            id=id,
            action=action,
            channel=channel,
            airbnb_connection_id=airbnb_connection_id,
            airbnb_listing_id=airbnb_listing_id,
            previous_sync_category=previous_sync_category,
            sync_category=sync_category,
            verified=verified,
            writable=writable,
        )


        airbnb_sync_category_switch_response.additional_properties = d
        return airbnb_sync_category_switch_response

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
