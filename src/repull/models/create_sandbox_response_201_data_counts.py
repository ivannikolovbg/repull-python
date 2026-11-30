from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateSandboxResponse201DataCounts")



@_attrs_define
class CreateSandboxResponse201DataCounts:
    """ 
        Attributes:
            listings (int | Unset):  Example: 3.
            reservations (int | Unset):  Example: 193.
            conversations (int | Unset):  Example: 195.
            reviews (int | Unset):  Example: 118.
     """

    listings: int | Unset = UNSET
    reservations: int | Unset = UNSET
    conversations: int | Unset = UNSET
    reviews: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listings = self.listings

        reservations = self.reservations

        conversations = self.conversations

        reviews = self.reviews


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listings is not UNSET:
            field_dict["listings"] = listings
        if reservations is not UNSET:
            field_dict["reservations"] = reservations
        if conversations is not UNSET:
            field_dict["conversations"] = conversations
        if reviews is not UNSET:
            field_dict["reviews"] = reviews

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listings = d.pop("listings", UNSET)

        reservations = d.pop("reservations", UNSET)

        conversations = d.pop("conversations", UNSET)

        reviews = d.pop("reviews", UNSET)

        create_sandbox_response_201_data_counts = cls(
            listings=listings,
            reservations=reservations,
            conversations=conversations,
            reviews=reviews,
        )


        create_sandbox_response_201_data_counts.additional_properties = d
        return create_sandbox_response_201_data_counts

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
