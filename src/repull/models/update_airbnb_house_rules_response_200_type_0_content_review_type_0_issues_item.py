from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_annotations_item import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemAnnotationsItem
  from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_guidance import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance





T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem:
    """ 
        Attributes:
            issue_type (str): `onerous_task`, `fees`, `fines`, `local_fines`, `personal_information`,
                `third_party_platform`, `contracts`, `security_deposit`, `contradiction`. Airbnb adds types over time: show
                unknown ones with their flagged text and the generic `guidance`. Example: fees.
            annotations (list[UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemAnnotationsItem]):
            guidance (UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance):
     """

    issue_type: str
    annotations: list[UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemAnnotationsItem]
    guidance: UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_annotations_item import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemAnnotationsItem
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_guidance import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance
        issue_type = self.issue_type

        annotations = []
        for annotations_item_data in self.annotations:
            annotations_item = annotations_item_data.to_dict()
            annotations.append(annotations_item)



        guidance = self.guidance.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "issueType": issue_type,
            "annotations": annotations,
            "guidance": guidance,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_annotations_item import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemAnnotationsItem
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item_guidance import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance
        d = dict(src_dict)
        issue_type = d.pop("issueType")

        annotations = []
        _annotations = d.pop("annotations")
        for annotations_item_data in (_annotations):
            annotations_item = UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemAnnotationsItem.from_dict(annotations_item_data)



            annotations.append(annotations_item)


        guidance = UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItemGuidance.from_dict(d.pop("guidance"))




        update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item = cls(
            issue_type=issue_type,
            annotations=annotations,
            guidance=guidance,
        )


        update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item.additional_properties = d
        return update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item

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
