from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_window_started_payload_channels_item_state import AirbnbOptimizeWindowStartedPayloadChannelsItemState






T = TypeVar("T", bound="AirbnbOptimizeWindowStartedPayloadChannelsItem")



@_attrs_define
class AirbnbOptimizeWindowStartedPayloadChannelsItem:
    """ 
        Attributes:
            channel (str): The channel, as `source` names channels. Example: booking.
            state (AirbnbOptimizeWindowStartedPayloadChannelsItemState): `closed`: the channel has the nights closed.
                `failed`: it refused; Repull retries every hour.
     """

    channel: str
    state: AirbnbOptimizeWindowStartedPayloadChannelsItemState
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        state = self.state.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "state": state,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = d.pop("channel")

        state = AirbnbOptimizeWindowStartedPayloadChannelsItemState(d.pop("state"))




        airbnb_optimize_window_started_payload_channels_item = cls(
            channel=channel,
            state=state,
        )


        airbnb_optimize_window_started_payload_channels_item.additional_properties = d
        return airbnb_optimize_window_started_payload_channels_item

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
