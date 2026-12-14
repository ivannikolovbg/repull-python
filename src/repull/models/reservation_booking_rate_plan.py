from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ReservationBookingRatePlan")



@_attrs_define
class ReservationBookingRatePlan:
    """ The rate plan the booking was sold on, with the inclusions the channel lists for it.

        Attributes:
            id (None | str): The channel's rate plan id. Example: 9589912.
            name (None | str): Rate plan name as the channel shows it. Example: Breakfast.
            benefits (list[str]): What the rate includes, as the channel names it (e.g. `Breakfast`, `Free WiFi`). `[]` when
                the channel lists none. Example: ['Breakfast', 'Free WiFi'].
     """

    id: None | str
    name: None | str
    benefits: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        name: None | str
        name = self.name

        benefits = self.benefits




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "benefits": benefits,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        benefits = cast(list[str], d.pop("benefits"))


        reservation_booking_rate_plan = cls(
            id=id,
            name=name,
            benefits=benefits,
        )


        reservation_booking_rate_plan.additional_properties = d
        return reservation_booking_rate_plan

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
