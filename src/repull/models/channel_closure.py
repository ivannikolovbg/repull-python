from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.channel_closure_reason import ChannelClosureReason
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ChannelClosure")



@_attrs_define
class ChannelClosure:
    """ A night closed on one channel while it stays open on another.

        Attributes:
            channel (str): The channel the night is closed on, as `source` names channels. Example: booking.
            reason (ChannelClosureReason): `airbnb_exclusive`: held for Airbnb by Optimize for Airbnb.
            until (datetime.date): The last day the night stays closed on this channel (the last day of the booking period).
                Example: 2026-09-30.
     """

    channel: str
    reason: ChannelClosureReason
    until: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        reason = self.reason.value

        until = self.until.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "reason": reason,
            "until": until,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = d.pop("channel")

        reason = ChannelClosureReason(d.pop("reason"))




        until = isoparse(d.pop("until")).date()




        channel_closure = cls(
            channel=channel,
            reason=reason,
            until=until,
        )


        channel_closure.additional_properties = d
        return channel_closure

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
