from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem





T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0:
    """ Airbnb's content review of this text (`null` when Airbnb has not reviewed it). Full detail: `GET
    /v1/channels/airbnb/listings/{id}/content-reviews`. See https://repull.dev/docs/channels/airbnb/content-review.

        Attributes:
            field_type (str | Unset): `requests_during_stay` (the house rules text) or `requests_before_checkout` (the
                checkout additional requests). Airbnb may add fields: handle unknown values. Example: requests_during_stay.
            review_status (str | Unset): `clear` — nothing found. `issues_found` — Airbnb found content it does not allow;
                it goes back to `clear` once the text is fixed. `issues_confirmed` — Airbnb confirmed the issue; it may lead to
                enforcement on the listing (the host can appeal in Airbnb). Handle unknown values. Example: issues_confirmed.
            issue_count (int | Unset):
            issues (list[UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem] | Unset):
            status_changed_at (datetime.datetime | None | Unset):
            details (str | Unset):  Example: GET /v1/channels/airbnb/listings/6250/content-reviews.
     """

    field_type: str | Unset = UNSET
    review_status: str | Unset = UNSET
    issue_count: int | Unset = UNSET
    issues: list[UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem] | Unset = UNSET
    status_changed_at: datetime.datetime | None | Unset = UNSET
    details: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem
        field_type = self.field_type

        review_status = self.review_status

        issue_count = self.issue_count

        issues: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.issues, Unset):
            issues = []
            for issues_item_data in self.issues:
                issues_item = issues_item_data.to_dict()
                issues.append(issues_item)



        status_changed_at: None | str | Unset
        if isinstance(self.status_changed_at, Unset):
            status_changed_at = UNSET
        elif isinstance(self.status_changed_at, datetime.datetime):
            status_changed_at = self.status_changed_at.isoformat()
        else:
            status_changed_at = self.status_changed_at

        details = self.details


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if field_type is not UNSET:
            field_dict["fieldType"] = field_type
        if review_status is not UNSET:
            field_dict["reviewStatus"] = review_status
        if issue_count is not UNSET:
            field_dict["issueCount"] = issue_count
        if issues is not UNSET:
            field_dict["issues"] = issues
        if status_changed_at is not UNSET:
            field_dict["statusChangedAt"] = status_changed_at
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_house_rules_response_200_type_0_content_review_type_0_issues_item import UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem
        d = dict(src_dict)
        field_type = d.pop("fieldType", UNSET)

        review_status = d.pop("reviewStatus", UNSET)

        issue_count = d.pop("issueCount", UNSET)

        _issues = d.pop("issues", UNSET)
        issues: list[UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem] | Unset = UNSET
        if _issues is not UNSET:
            issues = []
            for issues_item_data in _issues:
                issues_item = UpdateAirbnbHouseRulesResponse200Type0ContentReviewType0IssuesItem.from_dict(issues_item_data)



                issues.append(issues_item)


        def _parse_status_changed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_changed_at_type_0 = isoparse(data)



                return status_changed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        status_changed_at = _parse_status_changed_at(d.pop("statusChangedAt", UNSET))


        details = d.pop("details", UNSET)

        update_airbnb_house_rules_response_200_type_0_content_review_type_0 = cls(
            field_type=field_type,
            review_status=review_status,
            issue_count=issue_count,
            issues=issues,
            status_changed_at=status_changed_at,
            details=details,
        )


        update_airbnb_house_rules_response_200_type_0_content_review_type_0.additional_properties = d
        return update_airbnb_house_rules_response_200_type_0_content_review_type_0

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
