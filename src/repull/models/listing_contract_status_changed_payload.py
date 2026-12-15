from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_contract_status_changed_payload_status import ListingContractStatusChangedPayloadStatus
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.listing_webhook_object import ListingWebhookObject





T = TypeVar("T", bound="ListingContractStatusChangedPayload")



@_attrs_define
class ListingContractStatusChangedPayload:
    """ Payload for `listing.contract.status_changed`: a rental agreement file on an Airbnb listing passed Airbnb's check
    (`active`), failed it (`failed`), was still being checked at Repull's last check 48 minutes after the upload
    (`check_timed_out`), or a language was deleted (`deleted`). One event per file per outcome, for every workspace that
    has the listing. Guide: https://repull.dev/docs/channels/airbnb/contracts.

        Attributes:
            object_ (ListingWebhookObject): The listing, in the shape `GET /v1/listings/{id}` returns. Hydrated at delivery,
                so a receiver gets the listing rather than a reason to fetch one.
            locale (str): The language of the file. Example: en.
            status (ListingContractStatusChangedPayloadStatus): `active`: guests see the file. `failed`: Airbnb did not
                approve it — upload a corrected file. `check_timed_out`: Airbnb had not finished 48 minutes after the upload;
                read `GET …/contracts` later. `deleted`: the language was removed.
            previous_status (None | str): `in_review` for an upload; the file's status before a delete. Example: in_review.
            upload_id (None | str): The `uploadId` the upload answered with; `null` on `deleted`. Example:
                ctu_6f1c2a9d4b7e8a0c3d5f1e2b.
            original_file_name (None | str):  Example: agreement.pdf.
            serving_uri (None | str): Where guests download the file (on `active`).
            replaced_active_file (bool): On `active`: the new file replaced the language's previous file.
            contract_deleted (bool): On `deleted`: this was the last file, so the listing has no contract any more.
            reason (None | str): Why, on `failed` and `check_timed_out`.
            status_changed_at (datetime.datetime):
     """

    object_: ListingWebhookObject
    locale: str
    status: ListingContractStatusChangedPayloadStatus
    previous_status: None | str
    upload_id: None | str
    original_file_name: None | str
    serving_uri: None | str
    replaced_active_file: bool
    contract_deleted: bool
    reason: None | str
    status_changed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_webhook_object import ListingWebhookObject
        object_ = self.object_.to_dict()

        locale = self.locale

        status = self.status.value

        previous_status: None | str
        previous_status = self.previous_status

        upload_id: None | str
        upload_id = self.upload_id

        original_file_name: None | str
        original_file_name = self.original_file_name

        serving_uri: None | str
        serving_uri = self.serving_uri

        replaced_active_file = self.replaced_active_file

        contract_deleted = self.contract_deleted

        reason: None | str
        reason = self.reason

        status_changed_at = self.status_changed_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "locale": locale,
            "status": status,
            "previousStatus": previous_status,
            "uploadId": upload_id,
            "originalFileName": original_file_name,
            "servingUri": serving_uri,
            "replacedActiveFile": replaced_active_file,
            "contractDeleted": contract_deleted,
            "reason": reason,
            "statusChangedAt": status_changed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_webhook_object import ListingWebhookObject
        d = dict(src_dict)
        object_ = ListingWebhookObject.from_dict(d.pop("object"))




        locale = d.pop("locale")

        status = ListingContractStatusChangedPayloadStatus(d.pop("status"))




        def _parse_previous_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_status = _parse_previous_status(d.pop("previousStatus"))


        def _parse_upload_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        upload_id = _parse_upload_id(d.pop("uploadId"))


        def _parse_original_file_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original_file_name = _parse_original_file_name(d.pop("originalFileName"))


        def _parse_serving_uri(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        serving_uri = _parse_serving_uri(d.pop("servingUri"))


        replaced_active_file = d.pop("replacedActiveFile")

        contract_deleted = d.pop("contractDeleted")

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        status_changed_at = isoparse(d.pop("statusChangedAt"))




        listing_contract_status_changed_payload = cls(
            object_=object_,
            locale=locale,
            status=status,
            previous_status=previous_status,
            upload_id=upload_id,
            original_file_name=original_file_name,
            serving_uri=serving_uri,
            replaced_active_file=replaced_active_file,
            contract_deleted=contract_deleted,
            reason=reason,
            status_changed_at=status_changed_at,
        )


        listing_contract_status_changed_payload.additional_properties = d
        return listing_contract_status_changed_payload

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
