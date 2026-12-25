from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_window_ended_payload_reason import AirbnbOptimizeWindowEndedPayloadReason
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_optimize_window_object import AirbnbOptimizeWindowObject





T = TypeVar("T", bound="AirbnbOptimizeWindowEndedPayload")



@_attrs_define
class AirbnbOptimizeWindowEndedPayload:
    """ Payload for `airbnb.optimize.window_ended`: a hold whose window had started ended — the free nights reopen on the
    other channels (booked or blocked nights stay closed). Sent once per hold.

        Attributes:
            object_ (AirbnbOptimizeWindowObject): The hold an Optimize for Airbnb window event is about: nights kept for
                Airbnb during a booking period. Read the listing's holds with `GET /v1/channels/airbnb/listings/{id}/optimize`.
            reason (AirbnbOptimizeWindowEndedPayloadReason): `booking_period_over`: the booking period ended. `opted_out`:
                the host opted out. `opportunity_gone`: Airbnb withdrew the opportunity. `opportunity_changed` / `redecided`:
                replaced by a new hold (a `window_started` for it follows when it is in force). `rolled_back`: the opt-in was
                withdrawn.
            ended_at (datetime.datetime):
     """

    object_: AirbnbOptimizeWindowObject
    reason: AirbnbOptimizeWindowEndedPayloadReason
    ended_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_window_object import AirbnbOptimizeWindowObject
        object_ = self.object_.to_dict()

        reason = self.reason.value

        ended_at = self.ended_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "reason": reason,
            "endedAt": ended_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_window_object import AirbnbOptimizeWindowObject
        d = dict(src_dict)
        object_ = AirbnbOptimizeWindowObject.from_dict(d.pop("object"))




        reason = AirbnbOptimizeWindowEndedPayloadReason(d.pop("reason"))




        ended_at = isoparse(d.pop("endedAt"))




        airbnb_optimize_window_ended_payload = cls(
            object_=object_,
            reason=reason,
            ended_at=ended_at,
        )


        airbnb_optimize_window_ended_payload.additional_properties = d
        return airbnb_optimize_window_ended_payload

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
