from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ReservationFinancialsRatePlanType0")



@_attrs_define
class ReservationFinancialsRatePlanType0:
    """ The channel rate plan the booking was sold on. `null` when the channel did not state it. Filled for Booking.com
    Extranet reservations; `id` is the Booking.com rate id, or `null` when the rate plan no longer exists on the
    property.

        Attributes:
            id (None | str): Channel rate plan id (Booking.com rate id). Example: 70403228.
            name (None | str): Rate plan name as the channel shows it, without the deals applied to the booking. Example:
                3Nights Rate.
     """

    id: None | str
    name: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        name: None | str
        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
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


        reservation_financials_rate_plan_type_0 = cls(
            id=id,
            name=name,
        )


        reservation_financials_rate_plan_type_0.additional_properties = d
        return reservation_financials_rate_plan_type_0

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
