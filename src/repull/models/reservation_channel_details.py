from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_channel_details_airbnb import ReservationChannelDetailsAirbnb





T = TypeVar("T", bound="ReservationChannelDetails")



@_attrs_define
class ReservationChannelDetails:
    """ Airbnb reservations only: what Airbnb-specific programs applied to the booking. Omitted on every other reservation.

        Attributes:
            airbnb (ReservationChannelDetailsAirbnb):
     """

    airbnb: ReservationChannelDetailsAirbnb
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_channel_details_airbnb import ReservationChannelDetailsAirbnb
        airbnb = self.airbnb.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "airbnb": airbnb,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_channel_details_airbnb import ReservationChannelDetailsAirbnb
        d = dict(src_dict)
        airbnb = ReservationChannelDetailsAirbnb.from_dict(d.pop("airbnb"))




        reservation_channel_details = cls(
            airbnb=airbnb,
        )


        reservation_channel_details.additional_properties = d
        return reservation_channel_details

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
