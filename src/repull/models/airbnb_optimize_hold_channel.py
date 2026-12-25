from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_hold_channel_state import AirbnbOptimizeHoldChannelState
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="AirbnbOptimizeHoldChannel")



@_attrs_define
class AirbnbOptimizeHoldChannel:
    """ What one other channel is doing for a hold.

        Attributes:
            channel (str): The channel, as `source` names channels. Example: booking.
            external_id (str): The channel's id for the listing (room, unit or property). Example: 123456701.
            state (AirbnbOptimizeHoldChannelState): `scheduled`: the booking period has not started. `pending`: being closed
                now. `closed`: the channel has the nights closed. `failed`: the channel refused; Repull retries every hour.
                `reopened`: the hold ended and the free nights were reopened.
            error (None | str): Why the last push failed.
            updated_at (datetime.datetime | None): When Repull last pushed this hold to the channel.
     """

    channel: str
    external_id: str
    state: AirbnbOptimizeHoldChannelState
    error: None | str
    updated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        external_id = self.external_id

        state = self.state.value

        error: None | str
        error = self.error

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "externalId": external_id,
            "state": state,
            "error": error,
            "updatedAt": updated_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = d.pop("channel")

        external_id = d.pop("externalId")

        state = AirbnbOptimizeHoldChannelState(d.pop("state"))




        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        airbnb_optimize_hold_channel = cls(
            channel=channel,
            external_id=external_id,
            state=state,
            error=error,
            updated_at=updated_at,
        )


        airbnb_optimize_hold_channel.additional_properties = d
        return airbnb_optimize_hold_channel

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
