from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="LengthOfStayCapabilitiesDiscounts")



@_attrs_define
class LengthOfStayCapabilitiesDiscounts:
    """ 
        Attributes:
            airbnb (bool | Unset):
            booking (bool | Unset):
            vrbo (bool | Unset):
     """

    airbnb: bool | Unset = UNSET
    booking: bool | Unset = UNSET
    vrbo: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        airbnb = self.airbnb

        booking = self.booking

        vrbo = self.vrbo


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb is not UNSET:
            field_dict["airbnb"] = airbnb
        if booking is not UNSET:
            field_dict["booking"] = booking
        if vrbo is not UNSET:
            field_dict["vrbo"] = vrbo

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        airbnb = d.pop("airbnb", UNSET)

        booking = d.pop("booking", UNSET)

        vrbo = d.pop("vrbo", UNSET)

        length_of_stay_capabilities_discounts = cls(
            airbnb=airbnb,
            booking=booking,
            vrbo=vrbo,
        )


        length_of_stay_capabilities_discounts.additional_properties = d
        return length_of_stay_capabilities_discounts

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
