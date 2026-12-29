from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GuestReputationCategoryRatingsItem")



@_attrs_define
class GuestReputationCategoryRatingsItem:
    """ 
        Attributes:
            category (str | Unset): e.g. `cleanliness`, `communication`, `respect_house_rules`. Example: cleanliness.
            rating (float | Unset):  Example: 5.
            count (int | Unset): How many ratings the category has. Example: 7.
     """

    category: str | Unset = UNSET
    rating: float | Unset = UNSET
    count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        category = self.category

        rating = self.rating

        count = self.count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if category is not UNSET:
            field_dict["category"] = category
        if rating is not UNSET:
            field_dict["rating"] = rating
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = d.pop("category", UNSET)

        rating = d.pop("rating", UNSET)

        count = d.pop("count", UNSET)

        guest_reputation_category_ratings_item = cls(
            category=category,
            rating=rating,
            count=count,
        )


        guest_reputation_category_ratings_item.additional_properties = d
        return guest_reputation_category_ratings_item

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
