from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetAirbnbContentReviewsResponse200DataSummary")



@_attrs_define
class GetAirbnbContentReviewsResponse200DataSummary:
    """ 
        Attributes:
            fields_reviewed (int):
            issue_count (int):
            has_issues (bool): Any field not `clear`.
            has_confirmed_issues (bool): Any field `issues_confirmed`.
     """

    fields_reviewed: int
    issue_count: int
    has_issues: bool
    has_confirmed_issues: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        fields_reviewed = self.fields_reviewed

        issue_count = self.issue_count

        has_issues = self.has_issues

        has_confirmed_issues = self.has_confirmed_issues


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "fieldsReviewed": fields_reviewed,
            "issueCount": issue_count,
            "hasIssues": has_issues,
            "hasConfirmedIssues": has_confirmed_issues,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fields_reviewed = d.pop("fieldsReviewed")

        issue_count = d.pop("issueCount")

        has_issues = d.pop("hasIssues")

        has_confirmed_issues = d.pop("hasConfirmedIssues")

        get_airbnb_content_reviews_response_200_data_summary = cls(
            fields_reviewed=fields_reviewed,
            issue_count=issue_count,
            has_issues=has_issues,
            has_confirmed_issues=has_confirmed_issues,
        )


        get_airbnb_content_reviews_response_200_data_summary.additional_properties = d
        return get_airbnb_content_reviews_response_200_data_summary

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
