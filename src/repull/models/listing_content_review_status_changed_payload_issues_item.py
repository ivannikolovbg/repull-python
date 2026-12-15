from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.listing_content_review_status_changed_payload_issues_item_annotations_item import ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem





T = TypeVar("T", bound="ListingContentReviewStatusChangedPayloadIssuesItem")



@_attrs_define
class ListingContentReviewStatusChangedPayloadIssuesItem:
    """ 
        Attributes:
            issue_type (str): `onerous_task`, `fees`, `fines`, `local_fines`, `personal_information`,
                `third_party_platform`, `contracts`, `security_deposit`, `contradiction`, or a newer type. Example: fees.
            annotations (list[ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem]):
     """

    issue_type: str
    annotations: list[ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_review_status_changed_payload_issues_item_annotations_item import ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem
        issue_type = self.issue_type

        annotations = []
        for annotations_item_data in self.annotations:
            annotations_item = annotations_item_data.to_dict()
            annotations.append(annotations_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "issueType": issue_type,
            "annotations": annotations,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_review_status_changed_payload_issues_item_annotations_item import ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem
        d = dict(src_dict)
        issue_type = d.pop("issueType")

        annotations = []
        _annotations = d.pop("annotations")
        for annotations_item_data in (_annotations):
            annotations_item = ListingContentReviewStatusChangedPayloadIssuesItemAnnotationsItem.from_dict(annotations_item_data)



            annotations.append(annotations_item)


        listing_content_review_status_changed_payload_issues_item = cls(
            issue_type=issue_type,
            annotations=annotations,
        )


        listing_content_review_status_changed_payload_issues_item.additional_properties = d
        return listing_content_review_status_changed_payload_issues_item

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
