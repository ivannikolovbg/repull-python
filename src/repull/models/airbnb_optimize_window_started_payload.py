from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_optimize_window_object import AirbnbOptimizeWindowObject
  from ..models.airbnb_optimize_window_started_payload_channels_item import AirbnbOptimizeWindowStartedPayloadChannelsItem





T = TypeVar("T", bound="AirbnbOptimizeWindowStartedPayload")



@_attrs_define
class AirbnbOptimizeWindowStartedPayload:
    """ Payload for `airbnb.optimize.window_started`: an opted-in hold came into force — its nights now sell on Airbnb only,
    and Repull is closing them on every other connected channel until `object.bookingPeriod.end`. `channels` says what
    each channel did with that push: `closed`, or `failed` (Repull retries every hour; `GET
    /v1/channels/airbnb/listings/{id}/optimize` shows the current state). Sent once per hold: when the booking period
    begins, or at the opt-in when it is already running.

        Attributes:
            object_ (AirbnbOptimizeWindowObject): The hold an Optimize for Airbnb window event is about: nights kept for
                Airbnb during a booking period. Read the listing's holds with `GET /v1/channels/airbnb/listings/{id}/optimize`.
            channels (list[AirbnbOptimizeWindowStartedPayloadChannelsItem]): Each other connected channel and what it did
                with the push that closes the nights.
            started_at (datetime.datetime):
     """

    object_: AirbnbOptimizeWindowObject
    channels: list[AirbnbOptimizeWindowStartedPayloadChannelsItem]
    started_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_window_object import AirbnbOptimizeWindowObject
        from ..models.airbnb_optimize_window_started_payload_channels_item import AirbnbOptimizeWindowStartedPayloadChannelsItem
        object_ = self.object_.to_dict()

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)



        started_at = self.started_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "channels": channels,
            "startedAt": started_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_window_object import AirbnbOptimizeWindowObject
        from ..models.airbnb_optimize_window_started_payload_channels_item import AirbnbOptimizeWindowStartedPayloadChannelsItem
        d = dict(src_dict)
        object_ = AirbnbOptimizeWindowObject.from_dict(d.pop("object"))




        channels = []
        _channels = d.pop("channels")
        for channels_item_data in (_channels):
            channels_item = AirbnbOptimizeWindowStartedPayloadChannelsItem.from_dict(channels_item_data)



            channels.append(channels_item)


        started_at = isoparse(d.pop("startedAt"))




        airbnb_optimize_window_started_payload = cls(
            object_=object_,
            channels=channels,
            started_at=started_at,
        )


        airbnb_optimize_window_started_payload.additional_properties = d
        return airbnb_optimize_window_started_payload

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
