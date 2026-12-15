from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200AppliedTo")



@_attrs_define
class UpdateAirbnbPropertyResponse200AppliedTo:
    """ 
        Attributes:
            property_ (list[str] | Unset):
            listing (list[str] | Unset):
     """

    property_: list[str] | Unset = UNSET
    listing: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        property_: list[str] | Unset = UNSET
        if not isinstance(self.property_, Unset):
            property_ = self.property_



        listing: list[str] | Unset = UNSET
        if not isinstance(self.listing, Unset):
            listing = self.listing




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_ is not UNSET:
            field_dict["property"] = property_
        if listing is not UNSET:
            field_dict["listing"] = listing

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        property_ = cast(list[str], d.pop("property", UNSET))


        listing = cast(list[str], d.pop("listing", UNSET))


        update_airbnb_property_response_200_applied_to = cls(
            property_=property_,
            listing=listing,
        )


        update_airbnb_property_response_200_applied_to.additional_properties = d
        return update_airbnb_property_response_200_applied_to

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
