from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.decline_reservation_request_body_reason import DeclineReservationRequestBodyReason
from ..types import UNSET, Unset






T = TypeVar("T", bound="DeclineReservationRequestBody")



@_attrs_define
class DeclineReservationRequestBody:
    """ 
        Attributes:
            reason (DeclineReservationRequestBodyReason): Why you decline. Airbnb’s own reasons: `dates_not_available` — the
                dates are taken; `not_a_good_fit` — the booking is not a good fit; `waiting_for_better_reservation` — you are
                holding the dates for a better booking; `not_comfortable` — you are not comfortable with the booking.

                Older values, still accepted: on Airbnb each is sent as the nearest of Airbnb’s reasons — `listing_not_ready`
                and `different_dates_needed` → `dates_not_available`; `spam` → `not_comfortable`; `other` → `not_a_good_fit`.

                On Booking.com each is sent as Booking’s own rejection reason: `dates_not_available` and
                `different_dates_needed` → `DATES_NOT_AVAILABLE`; `not_a_good_fit`, `waiting_for_better_reservation` and
                `listing_not_ready` → `POLICY_DONT_FIT_NEEDS`; `not_comfortable` and `spam` → `NOT_COMFORTABLE`; `other` →
                `MISSING_INFORMATION`.

                On Vrbo only `dates_not_available` has a counterpart (Vrbo’s “dates unavailable”).
            message (str): Sent to the guest with the decline (on Booking.com, as a message in the request’s conversation).
                Example: Sorry, those dates are no longer available..
            message_to_airbnb (str | Unset): Airbnb only, optional: a private note to Airbnb with the decline (Airbnb’s
                `decline_message_to_airbnb`). The guest never sees it. Refused with `422 invalid_params` on other channels.
                Example: The guest asked to bring 12 people for a party..
     """

    reason: DeclineReservationRequestBodyReason
    message: str
    message_to_airbnb: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason.value

        message = self.message

        message_to_airbnb = self.message_to_airbnb


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "reason": reason,
            "message": message,
        })
        if message_to_airbnb is not UNSET:
            field_dict["messageToAirbnb"] = message_to_airbnb

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = DeclineReservationRequestBodyReason(d.pop("reason"))




        message = d.pop("message")

        message_to_airbnb = d.pop("messageToAirbnb", UNSET)

        decline_reservation_request_body = cls(
            reason=reason,
            message=message,
            message_to_airbnb=message_to_airbnb,
        )

        return decline_reservation_request_body

