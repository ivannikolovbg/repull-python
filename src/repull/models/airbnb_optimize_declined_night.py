from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_optimize_declined_night_status import AirbnbOptimizeDeclinedNightStatus
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="AirbnbOptimizeDeclinedNight")



@_attrs_define
class AirbnbOptimizeDeclinedNight:
    """ A stay night that was not kept for Airbnb.

        Attributes:
            night (datetime.date):
            status (AirbnbOptimizeDeclinedNightStatus): `ALREADY_BOOKED`: a reservation holds it. `NOT_AVAILABLE`: it is
                blocked. `NOT_ALLOWED`: it cannot be held on this listing (for example a multi-unit listing, or a listing whose
                calendar a PMS publishes).
            reason (None | str):  Example: reservation.
            message (None | str): A sentence you can show the host.
     """

    night: datetime.date
    status: AirbnbOptimizeDeclinedNightStatus
    reason: None | str
    message: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        night = self.night.isoformat()

        status = self.status.value

        reason: None | str
        reason = self.reason

        message: None | str
        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "night": night,
            "status": status,
            "reason": reason,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        night = isoparse(d.pop("night")).date()




        status = AirbnbOptimizeDeclinedNightStatus(d.pop("status"))




        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))


        airbnb_optimize_declined_night = cls(
            night=night,
            status=status,
            reason=reason,
            message=message,
        )


        airbnb_optimize_declined_night.additional_properties = d
        return airbnb_optimize_declined_night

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
