from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem")



@_attrs_define
class ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem:
    """ 
        Attributes:
            start_index (int):  Example: 26.
            end_index (int): Inclusive. Example: 44.
            substring (str):  Example: $5 fee for cleaning.
     """

    start_index: int
    end_index: int
    substring: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start_index = self.start_index

        end_index = self.end_index

        substring = self.substring


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "startIndex": start_index,
            "endIndex": end_index,
            "substring": substring,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start_index = d.pop("startIndex")

        end_index = d.pop("endIndex")

        substring = d.pop("substring")

        listing_content_review_status_changed_payload_issues_item_annotations_item = cls(
            start_index=start_index,
            end_index=end_index,
            substring=substring,
        )


        listing_content_review_status_changed_payload_issues_item_annotations_item.additional_properties = d
        return listing_content_review_status_changed_payload_issues_item_annotations_item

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
