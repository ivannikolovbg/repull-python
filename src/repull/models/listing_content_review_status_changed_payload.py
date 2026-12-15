from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_content_review_status_changed_payload_detected_by import ListingContentReviewStatusChangedPayloadDetectedBy
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.listing_content_review_status_changed_payload_issues_item import ListingContentReviewStatusChangedPayloadIssuesItem
  from ..models.listing_webhook_object import ListingWebhookObject





T = TypeVar("T", bound="ListingContentReviewStatusChangedPayload")



@_attrs_define
class ListingContentReviewStatusChangedPayload:
    """ Payload for `listing.content_review.status_changed`: Airbnb's review of the text a host writes for guests changed —
    text was flagged (`issues_found`), an issue was confirmed (`issues_confirmed`, may lead to enforcement) or the text
    is clear again. One event per field per change, for every workspace that has the listing. Guide:
    https://repull.dev/docs/channels/airbnb/content-review.

        Attributes:
            object_ (ListingWebhookObject): The listing, in the shape `GET /v1/listings/{id}` returns. Hydrated at delivery,
                so a receiver gets the listing rather than a reason to fetch one.
            field_type (str): `requests_during_stay` (house rules) or `requests_before_checkout` (checkout additional
                requests). Handle unknown values. Example: requests_during_stay.
            review_status (str): `clear`, `issues_found` or `issues_confirmed`. Handle unknown values. Example:
                issues_confirmed.
            previous_review_status (None | str): The status before this change; `null` the first time Repull sees the field.
                Example: issues_found.
            issues (list[ListingContentReviewStatusChangedPayloadIssuesItem]): Empty when `reviewStatus` is `clear`.
            detected_by (ListingContentReviewStatusChangedPayloadDetectedBy): `airbnb_webhook`: Airbnb notified a confirmed
                or resolved issue. `sync`: Repull's listing sync found the change (the only way `issues_found` is seen, Airbnb
                does not notify it). `live_read`: found by `GET …/content-reviews?source=live`.
            status_changed_at (datetime.datetime):
     """

    object_: ListingWebhookObject
    field_type: str
    review_status: str
    previous_review_status: None | str
    issues: list[ListingContentReviewStatusChangedPayloadIssuesItem]
    detected_by: ListingContentReviewStatusChangedPayloadDetectedBy
    status_changed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_review_status_changed_payload_issues_item import ListingContentReviewStatusChangedPayloadIssuesItem
        from ..models.listing_webhook_object import ListingWebhookObject
        object_ = self.object_.to_dict()

        field_type = self.field_type

        review_status = self.review_status

        previous_review_status: None | str
        previous_review_status = self.previous_review_status

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)



        detected_by = self.detected_by.value

        status_changed_at = self.status_changed_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "fieldType": field_type,
            "reviewStatus": review_status,
            "previousReviewStatus": previous_review_status,
            "issues": issues,
            "detectedBy": detected_by,
            "statusChangedAt": status_changed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_review_status_changed_payload_issues_item import ListingContentReviewStatusChangedPayloadIssuesItem
        from ..models.listing_webhook_object import ListingWebhookObject
        d = dict(src_dict)
        object_ = ListingWebhookObject.from_dict(d.pop("object"))




        field_type = d.pop("fieldType")

        review_status = d.pop("reviewStatus")

        def _parse_previous_review_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_review_status = _parse_previous_review_status(d.pop("previousReviewStatus"))


        issues = []
        _issues = d.pop("issues")
        for issues_item_data in (_issues):
            issues_item = ListingContentReviewStatusChangedPayloadIssuesItem.from_dict(issues_item_data)



            issues.append(issues_item)


        detected_by = ListingContentReviewStatusChangedPayloadDetectedBy(d.pop("detectedBy"))




        status_changed_at = isoparse(d.pop("statusChangedAt"))




        listing_content_review_status_changed_payload = cls(
            object_=object_,
            field_type=field_type,
            review_status=review_status,
            previous_review_status=previous_review_status,
            issues=issues,
            detected_by=detected_by,
            status_changed_at=status_changed_at,
        )


        listing_content_review_status_changed_payload.additional_properties = d
        return listing_content_review_status_changed_payload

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
