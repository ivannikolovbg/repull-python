from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_content_reviews_response_200_data_fields_item_source import GetAirbnbContentReviewsResponse200DataFieldsItemSource
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_airbnb_content_reviews_response_200_data_fields_item_issues_item import GetAirbnbContentReviewsResponse200DataFieldsItemIssuesItem
  from ..models.get_airbnb_content_reviews_response_200_data_fields_item_repull_field_type_0 import GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0





T = TypeVar("T", bound="GetAirbnbContentReviewsResponse200DataFieldsItem")



@_attrs_define
class GetAirbnbContentReviewsResponse200DataFieldsItem:
    """ 
        Attributes:
            field_type (str): `requests_during_stay` (the house rules text) or `requests_before_checkout` (the checkout
                additional requests). Airbnb may add fields: handle unknown values. Example: requests_during_stay.
            repull_field (GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0 | None): The Repull field that
                holds the text Airbnb reviewed. `null` for a field Repull does not map yet.
            review_status (str): `clear` — nothing found. `issues_found` — Airbnb found content it does not allow; it goes
                back to `clear` once the text is fixed. `issues_confirmed` — Airbnb confirmed the issue; it may lead to
                enforcement on the listing (the host can appeal in Airbnb). Handle unknown values. Example: issues_confirmed.
            previous_review_status (None | str): The status before the last change, when known.
            issues (list[GetAirbnbContentReviewsResponse200DataFieldsItemIssuesItem]):
            status_changed_at (datetime.datetime | None): When Repull saw the review change.
            checked_at (datetime.datetime | None): When Repull last read or was told about this review.
            source (GetAirbnbContentReviewsResponse200DataFieldsItemSource): What told Repull about the current review.
     """

    field_type: str
    repull_field: GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0 | None
    review_status: str
    previous_review_status: None | str
    issues: list[GetAirbnbContentReviewsResponse200DataFieldsItemIssuesItem]
    status_changed_at: datetime.datetime | None
    checked_at: datetime.datetime | None
    source: GetAirbnbContentReviewsResponse200DataFieldsItemSource
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_content_reviews_response_200_data_fields_item_issues_item import GetAirbnbContentReviewsResponse200DataFieldsItemIssuesItem
        from ..models.get_airbnb_content_reviews_response_200_data_fields_item_repull_field_type_0 import GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0
        field_type = self.field_type

        repull_field: dict[str, Any] | None
        if isinstance(self.repull_field, GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0):
            repull_field = self.repull_field.to_dict()
        else:
            repull_field = self.repull_field

        review_status = self.review_status

        previous_review_status: None | str
        previous_review_status = self.previous_review_status

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)



        status_changed_at: None | str
        if isinstance(self.status_changed_at, datetime.datetime):
            status_changed_at = self.status_changed_at.isoformat()
        else:
            status_changed_at = self.status_changed_at

        checked_at: None | str
        if isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        source = self.source.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "fieldType": field_type,
            "repullField": repull_field,
            "reviewStatus": review_status,
            "previousReviewStatus": previous_review_status,
            "issues": issues,
            "statusChangedAt": status_changed_at,
            "checkedAt": checked_at,
            "source": source,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_airbnb_content_reviews_response_200_data_fields_item_issues_item import GetAirbnbContentReviewsResponse200DataFieldsItemIssuesItem
        from ..models.get_airbnb_content_reviews_response_200_data_fields_item_repull_field_type_0 import GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0
        d = dict(src_dict)
        field_type = d.pop("fieldType")

        def _parse_repull_field(data: object) -> GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                repull_field_type_0 = GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0.from_dict(data)



                return repull_field_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetAirbnbContentReviewsResponse200DataFieldsItemRepullFieldType0 | None, data)

        repull_field = _parse_repull_field(d.pop("repullField"))


        review_status = d.pop("reviewStatus")

        def _parse_previous_review_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_review_status = _parse_previous_review_status(d.pop("previousReviewStatus"))


        issues = []
        _issues = d.pop("issues")
        for issues_item_data in (_issues):
            issues_item = GetAirbnbContentReviewsResponse200DataFieldsItemIssuesItem.from_dict(issues_item_data)



            issues.append(issues_item)


        def _parse_status_changed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_changed_at_type_0 = isoparse(data)



                return status_changed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        status_changed_at = _parse_status_changed_at(d.pop("statusChangedAt"))


        def _parse_checked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = isoparse(data)



                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        checked_at = _parse_checked_at(d.pop("checkedAt"))


        source = GetAirbnbContentReviewsResponse200DataFieldsItemSource(d.pop("source"))




        get_airbnb_content_reviews_response_200_data_fields_item = cls(
            field_type=field_type,
            repull_field=repull_field,
            review_status=review_status,
            previous_review_status=previous_review_status,
            issues=issues,
            status_changed_at=status_changed_at,
            checked_at=checked_at,
            source=source,
        )


        get_airbnb_content_reviews_response_200_data_fields_item.additional_properties = d
        return get_airbnb_content_reviews_response_200_data_fields_item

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
