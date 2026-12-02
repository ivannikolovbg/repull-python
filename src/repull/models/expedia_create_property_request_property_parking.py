from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_create_property_request_property_parking_per import ExpediaCreatePropertyRequestPropertyParkingPer
from ..types import UNSET, Unset






T = TypeVar("T", bound="ExpediaCreatePropertyRequestPropertyParking")



@_attrs_define
class ExpediaCreatePropertyRequestPropertyParking:
    """ 
        Attributes:
            available (bool | Unset):
            price (float | Unset): Omit for free parking.
            per (ExpediaCreatePropertyRequestPropertyParkingPer | Unset):  Default:
                ExpediaCreatePropertyRequestPropertyParkingPer.DAY.
            covered (bool | Unset):
     """

    available: bool | Unset = UNSET
    price: float | Unset = UNSET
    per: ExpediaCreatePropertyRequestPropertyParkingPer | Unset = ExpediaCreatePropertyRequestPropertyParkingPer.DAY
    covered: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        available = self.available

        price = self.price

        per: str | Unset = UNSET
        if not isinstance(self.per, Unset):
            per = self.per.value


        covered = self.covered


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if available is not UNSET:
            field_dict["available"] = available
        if price is not UNSET:
            field_dict["price"] = price
        if per is not UNSET:
            field_dict["per"] = per
        if covered is not UNSET:
            field_dict["covered"] = covered

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available = d.pop("available", UNSET)

        price = d.pop("price", UNSET)

        _per = d.pop("per", UNSET)
        per: ExpediaCreatePropertyRequestPropertyParkingPer | Unset
        if isinstance(_per,  Unset):
            per = UNSET
        else:
            per = ExpediaCreatePropertyRequestPropertyParkingPer(_per)




        covered = d.pop("covered", UNSET)

        expedia_create_property_request_property_parking = cls(
            available=available,
            price=price,
            per=per,
            covered=covered,
        )


        expedia_create_property_request_property_parking.additional_properties = d
        return expedia_create_property_request_property_parking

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
