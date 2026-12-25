from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ReservationChannelDetailsAirbnb")



@_attrs_define
class ReservationChannelDetailsAirbnb:
    """ 
        Attributes:
            exclusive_for_airbnb (bool | None): `true` when the booked nights were held for Airbnb by Optimize for Airbnb
                when the booking arrived (closed on every other channel), `false` when they were not, `null` when not known
                (bookings made before Repull recorded it). See https://repull.dev/docs/channels/airbnb-optimize. Example: True.
     """

    exclusive_for_airbnb: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        exclusive_for_airbnb: bool | None
        exclusive_for_airbnb = self.exclusive_for_airbnb


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "exclusiveForAirbnb": exclusive_for_airbnb,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_exclusive_for_airbnb(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        exclusive_for_airbnb = _parse_exclusive_for_airbnb(d.pop("exclusiveForAirbnb"))


        reservation_channel_details_airbnb = cls(
            exclusive_for_airbnb=exclusive_for_airbnb,
        )


        reservation_channel_details_airbnb.additional_properties = d
        return reservation_channel_details_airbnb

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
