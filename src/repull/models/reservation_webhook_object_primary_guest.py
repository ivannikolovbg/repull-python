from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.guest_reputation import GuestReputation





T = TypeVar("T", bound="ReservationWebhookObjectPrimaryGuest")



@_attrs_define
class ReservationWebhookObjectPrimaryGuest:
    """ Who booked, as `primaryGuest` on `GET /v1/reservations/{id}` but without the guest's email or phone. Omitted when
    the reservation has no guest. On a `reservation.request.*` event it carries what the channel says about the guest,
    so the host can decide when the request lands.

        Attributes:
            reputation (GuestReputation | None | Unset): Same as `primaryGuest.reputation` on `GET /v1/reservations/{id}`:
                Airbnb reputation, or the Booking.com trust details of a Request to Book.
            reputation_at_booking (GuestReputation | None | Unset): Same as `primaryGuest.reputationAtBooking` on `GET
                /v1/reservations/{id}`.
     """

    reputation: GuestReputation | None | Unset = UNSET
    reputation_at_booking: GuestReputation | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.guest_reputation import GuestReputation
        reputation: dict[str, Any] | None | Unset
        if isinstance(self.reputation, Unset):
            reputation = UNSET
        elif isinstance(self.reputation, GuestReputation):
            reputation = self.reputation.to_dict()
        else:
            reputation = self.reputation

        reputation_at_booking: dict[str, Any] | None | Unset
        if isinstance(self.reputation_at_booking, Unset):
            reputation_at_booking = UNSET
        elif isinstance(self.reputation_at_booking, GuestReputation):
            reputation_at_booking = self.reputation_at_booking.to_dict()
        else:
            reputation_at_booking = self.reputation_at_booking


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reputation is not UNSET:
            field_dict["reputation"] = reputation
        if reputation_at_booking is not UNSET:
            field_dict["reputationAtBooking"] = reputation_at_booking

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.guest_reputation import GuestReputation
        d = dict(src_dict)
        def _parse_reputation(data: object) -> GuestReputation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reputation_type_1 = GuestReputation.from_dict(data)



                return reputation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GuestReputation | None | Unset, data)

        reputation = _parse_reputation(d.pop("reputation", UNSET))


        def _parse_reputation_at_booking(data: object) -> GuestReputation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reputation_at_booking_type_1 = GuestReputation.from_dict(data)



                return reputation_at_booking_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GuestReputation | None | Unset, data)

        reputation_at_booking = _parse_reputation_at_booking(d.pop("reputationAtBooking", UNSET))


        reservation_webhook_object_primary_guest = cls(
            reputation=reputation,
            reputation_at_booking=reputation_at_booking,
        )


        reservation_webhook_object_primary_guest.additional_properties = d
        return reservation_webhook_object_primary_guest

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
