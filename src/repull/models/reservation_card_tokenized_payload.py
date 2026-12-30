from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_webhook_object import ReservationWebhookObject
  from ..models.vault_card import VaultCard





T = TypeVar("T", bound="ReservationCardTokenizedPayload")



@_attrs_define
class ReservationCardTokenizedPayload:
    """ Payload for `reservation.card.tokenized`. `object` is the reservation as `GET /v1/reservations/{id}` returns it
    (with `card`); `card` is the masked card. Never the number or security code.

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
            card (VaultCard): A card in the card vault, masked. Never carries the card number or security code: see it once
                through `POST /v1/cards/{token}/reveal`.
     """

    object_: ReservationWebhookObject
    card: VaultCard
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_webhook_object import ReservationWebhookObject
        from ..models.vault_card import VaultCard
        object_ = self.object_.to_dict()

        card = self.card.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "object": object_,
            "card": card,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_webhook_object import ReservationWebhookObject
        from ..models.vault_card import VaultCard
        d = dict(src_dict)
        object_ = ReservationWebhookObject.from_dict(d.pop("object"))




        card = VaultCard.from_dict(d.pop("card"))




        reservation_card_tokenized_payload = cls(
            object_=object_,
            card=card,
        )


        reservation_card_tokenized_payload.additional_properties = d
        return reservation_card_tokenized_payload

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
