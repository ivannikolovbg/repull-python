from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_card_status_changed_payload_card_status import ReservationCardStatusChangedPayloadCardStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.reservation_card_status_changed_payload_previous_attributes import ReservationCardStatusChangedPayloadPreviousAttributes
  from ..models.reservation_webhook_object import ReservationWebhookObject





T = TypeVar("T", bound="ReservationCardStatusChangedPayload")



@_attrs_define
class ReservationCardStatusChangedPayload:
    """ Payload for `reservation.card.status_changed`. Booking.com changed its view of the guest's card on a booking (Smart
    Pay at Property). `data.object` is the reservation, filled out to the shape `GET /v1/reservations/{id}` returns; its
    `financials.cardStatus` is the new value.

        Attributes:
            object_ (ReservationWebhookObject): Lightweight reservation snapshot delivered as `data.object` on every
                reservation webhook event. Stable across `reservation.created`, `reservation.updated`, and
                `reservation.cancelled`. Fetch the full reservation via `GET /v1/reservations/{id}` if you need pricing, guest
                contact info, or audit history — those are deliberately omitted to keep deliveries small.

                **Stay terms are the one exception to that rule.** `cancellationPolicy`, `checkInTime` and `checkOutTime` ride
                on every delivery, because the decisions they drive — is a refund owed, when can housekeeping turn the unit over
                — are made at the moment the webhook lands, not on a follow-up fetch. They are operational parameters of the
                booking, not contact or payment data. Guest email, payment method and payment reference stay off the snapshot;
                see `GET /v1/reservations/{id}`.

                All three are `null` when the source channel did not supply them. They are never defaulted: a fabricated policy
                is worse than a missing one.
            card_status (ReservationCardStatusChangedPayloadCardStatus): The new card status. Example: verified.
            previous_attributes (ReservationCardStatusChangedPayloadPreviousAttributes): The card status before: `{
                "cardStatus": … }` (`null` the first time). Example: {'cardStatus': 'verified'}.
            revision (datetime.datetime | None | Unset): The reservation's `updatedAt` — order two deliveries about it
                without parsing the body.
     """

    object_: ReservationWebhookObject
    card_status: ReservationCardStatusChangedPayloadCardStatus
    previous_attributes: ReservationCardStatusChangedPayloadPreviousAttributes
    revision: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_card_status_changed_payload_previous_attributes import ReservationCardStatusChangedPayloadPreviousAttributes
        from ..models.reservation_webhook_object import ReservationWebhookObject
        object_ = self.object_.to_dict()

        card_status = self.card_status.value

        previous_attributes = self.previous_attributes.to_dict()

        revision: None | str | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        elif isinstance(self.revision, datetime.datetime):
            revision = self.revision.isoformat()
        else:
            revision = self.revision


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "cardStatus": card_status,
            "previousAttributes": previous_attributes,
        })
        if revision is not UNSET:
            field_dict["revision"] = revision

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_card_status_changed_payload_previous_attributes import ReservationCardStatusChangedPayloadPreviousAttributes
        from ..models.reservation_webhook_object import ReservationWebhookObject
        d = dict(src_dict)
        object_ = ReservationWebhookObject.from_dict(d.pop("object"))




        card_status = ReservationCardStatusChangedPayloadCardStatus(d.pop("cardStatus"))




        previous_attributes = ReservationCardStatusChangedPayloadPreviousAttributes.from_dict(d.pop("previousAttributes"))




        def _parse_revision(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revision_type_0 = isoparse(data)



                return revision_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))


        reservation_card_status_changed_payload = cls(
            object_=object_,
            card_status=card_status,
            previous_attributes=previous_attributes,
            revision=revision,
        )


        reservation_card_status_changed_payload.additional_properties = d
        return reservation_card_status_changed_payload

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
