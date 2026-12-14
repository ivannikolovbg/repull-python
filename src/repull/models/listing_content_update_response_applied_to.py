from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ListingContentUpdateResponseAppliedTo")



@_attrs_define
class ListingContentUpdateResponseAppliedTo:
    """ The `changed` sections by the level Airbnb holds them at. For a listing Airbnb grouped into a property
    (`airbnbPropertyId`), `address`, `checkInOut` and `policies` belong to the property: on Airbnb they are the same for
    every room of it. `property` is `[]` for a listing that is not grouped.

        Attributes:
            property_ (list[str]):  Example: ['checkInOut'].
            listing (list[str]):  Example: ['title'].
     """

    property_: list[str]
    listing: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        property_ = self.property_



        listing = self.listing




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "property": property_,
            "listing": listing,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        property_ = cast(list[str], d.pop("property"))


        listing = cast(list[str], d.pop("listing"))


        listing_content_update_response_applied_to = cls(
            property_=property_,
            listing=listing,
        )


        listing_content_update_response_applied_to.additional_properties = d
        return listing_content_update_response_applied_to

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
