from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_seamless_entry_disconnected_payload_reason import AirbnbSeamlessEntryDisconnectedPayloadReason
from ..models.airbnb_seamless_entry_disconnected_payload_status import AirbnbSeamlessEntryDisconnectedPayloadStatus
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.listing_webhook_object import ListingWebhookObject





T = TypeVar("T", bound="AirbnbSeamlessEntryDisconnectedPayload")



@_attrs_define
class AirbnbSeamlessEntryDisconnectedPayload:
    """ Payload for `airbnb.seamless_entry.disconnected`: the host removed the lock from Seamless Entry on Airbnb. Repull
    stops sending door codes to Airbnb for the listing; guests still get their codes the usual way. Turn it on again
    with `PUT /v1/channels/airbnb/listings/{id}/seamless-entry` `{ "enabled": true }`. Sent once each time the listing
    goes from on to disconnected. Guide: https://repull.dev/docs/channels/airbnb-seamless-entry.

        Attributes:
            object_ (ListingWebhookObject): The listing, in the shape `GET /v1/listings/{id}` returns. Hydrated at delivery,
                so a receiver gets the listing rather than a reason to fetch one.
            status (AirbnbSeamlessEntryDisconnectedPayloadStatus): The listing's Seamless Entry `status` now.
            reason (AirbnbSeamlessEntryDisconnectedPayloadReason): `removed_on_airbnb`: the host removed the lock from
                Seamless Entry in Airbnb.
            disconnected_at (datetime.datetime):
     """

    object_: ListingWebhookObject
    status: AirbnbSeamlessEntryDisconnectedPayloadStatus
    reason: AirbnbSeamlessEntryDisconnectedPayloadReason
    disconnected_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_webhook_object import ListingWebhookObject
        object_ = self.object_.to_dict()

        status = self.status.value

        reason = self.reason.value

        disconnected_at = self.disconnected_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "status": status,
            "reason": reason,
            "disconnectedAt": disconnected_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_webhook_object import ListingWebhookObject
        d = dict(src_dict)
        object_ = ListingWebhookObject.from_dict(d.pop("object"))




        status = AirbnbSeamlessEntryDisconnectedPayloadStatus(d.pop("status"))




        reason = AirbnbSeamlessEntryDisconnectedPayloadReason(d.pop("reason"))




        disconnected_at = isoparse(d.pop("disconnectedAt"))




        airbnb_seamless_entry_disconnected_payload = cls(
            object_=object_,
            status=status,
            reason=reason,
            disconnected_at=disconnected_at,
        )


        airbnb_seamless_entry_disconnected_payload.additional_properties = d
        return airbnb_seamless_entry_disconnected_payload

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
