from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_financials_card_status_type_1 import ReservationFinancialsCardStatusType1
from ..models.reservation_financials_card_status_type_2_type_1 import ReservationFinancialsCardStatusType2Type1
from ..models.reservation_financials_card_status_type_3_type_1 import ReservationFinancialsCardStatusType3Type1
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.reservation_financials_rate_plan_type_0 import ReservationFinancialsRatePlanType0
  from ..models.reservation_guest_financials import ReservationGuestFinancials
  from ..models.reservation_host_financials import ReservationHostFinancials





T = TypeVar("T", bound="ReservationFinancials")



@_attrs_define
class ReservationFinancials:
    """ Normalized money block. `totalPrice` is a `number` (NOT a decimal-as-string) — the legacy top-level `totalPrice`
    string field is kept on the parent for back-compat but is deprecated. `totalPrice` is the GUEST-side stay total
    (what the guest paid), NOT the host payout.

    The full host/guest breakdown — accommodation subtotal, discounts, cleaning and other guest fees, channel service
    fees split host/guest, tax lines, and the expected host payout — is served inline under `host` and `guest` for EVERY
    channel. (Earlier versions of this spec sent you to `GET /v1/channels/airbnb/transactions` for the host payout; that
    endpoint is Airbnb-only and is no longer the place to look for a reservation's financials. It remains useful for
    settlement-level detail — actual payout dates and settlement status — which the reservation record does not carry.)

    Not yet served here: individual guest **payment records** (charges, refunds, schedules) and post-booking
    **adjustments** — neither is stored on the reservation breakdown.

        Attributes:
            total_price (float | None | Unset): GUEST-side stay total in `currency` — what the guest paid, not the host
                payout. Number, not string. For the host payout see `financials.host.revenue`. Example: 1250.
            currency (None | str | Unset): ISO 4217 currency code. Example: USD.
            payment_status (None | str | Unset): Payment lifecycle status (e.g. `pending`, `paid`, `refunded`).
            cancellation_policy (str | Unset): The cancellation policy the booking was made under, verbatim from the
                channel. Airbnb codes look like `strict_14_with_grace_period`, `moderate`, `flexible`,
                `tiered_pricing_non_refundable`. Booking.com reports a numeric policy id on an official connection, and on an
                Extranet connection the policy exactly as Booking.com shows it on the reservation (e.g. `The guest can cancel
                free of charge until 7 days before arrival. The guest will be charged 50% of the total price if they cancel in
                the 7 days before arrival.`). Omitted when the channel did not supply one. Example: strict_14_with_grace_period.
            free_cancellation_until (datetime.datetime | None | Unset): The last moment the guest can cancel free of charge
                (ISO 8601, UTC), worked out from the policy against the check-in date in the property's own time zone. `null`
                when cancelling is never free (non-refundable, or charged from the moment of booking) or the channel did not
                state the policy. Filled for Booking.com Extranet reservations. Example: 2026-12-18T22:00:00.000Z.
            rate_plan (None | ReservationFinancialsRatePlanType0 | Unset): The rate plan the booking was sold on. `null`
                when the source did not state it. Filled for Booking.com Extranet and Expedia reservations, and for bookings
                through Cloudbeds; `id` is `null` when the rate plan no longer exists on the property.
            host (ReservationHostFinancials | Unset): HOST-side view of the stay — what it looks like on the host ledger.
                Projected from the reservation's own stored price breakdown, so it is available on every channel (Airbnb,
                Booking.com, VRBO, direct, owner), not just Airbnb.

                **Nothing here is synthesised.** A property is present only when the source breakdown genuinely carries it; a
                component the channel never reported is OMITTED rather than returned as `0`. An empty array means the channel
                reported an empty collection.
            guest (ReservationGuestFinancials | Unset): GUEST-side view of the stay — what the guest was actually charged.
                Same non-fabrication rule as `ReservationHostFinancials`: absent components are omitted, never zero-filled.
            card_status (None | ReservationFinancialsCardStatusType1 | ReservationFinancialsCardStatusType2Type1 |
                ReservationFinancialsCardStatusType3Type1 | Unset): Booking.com bookings (Smart Pay at Property): Booking.com's
                view of the guest's card. `verified` — the card checked out; `check_failed` — Booking.com's first card check
                failed; `invalid` — the card was reported or found invalid; `pending_update` — the guest was asked for a new
                card and has not given one; `unknown` — Booking.com could not tell. `null` on every other channel, and on a
                Booking.com booking until Booking.com reports one. When it changes, `reservation.card.status_changed` fires.
                Example: verified.
     """

    total_price: float | None | Unset = UNSET
    currency: None | str | Unset = UNSET
    payment_status: None | str | Unset = UNSET
    cancellation_policy: str | Unset = UNSET
    free_cancellation_until: datetime.datetime | None | Unset = UNSET
    rate_plan: None | ReservationFinancialsRatePlanType0 | Unset = UNSET
    host: ReservationHostFinancials | Unset = UNSET
    guest: ReservationGuestFinancials | Unset = UNSET
    card_status: None | ReservationFinancialsCardStatusType1 | ReservationFinancialsCardStatusType2Type1 | ReservationFinancialsCardStatusType3Type1 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_financials_rate_plan_type_0 import ReservationFinancialsRatePlanType0
        from ..models.reservation_guest_financials import ReservationGuestFinancials
        from ..models.reservation_host_financials import ReservationHostFinancials
        total_price: float | None | Unset
        if isinstance(self.total_price, Unset):
            total_price = UNSET
        else:
            total_price = self.total_price

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        payment_status: None | str | Unset
        if isinstance(self.payment_status, Unset):
            payment_status = UNSET
        else:
            payment_status = self.payment_status

        cancellation_policy = self.cancellation_policy

        free_cancellation_until: None | str | Unset
        if isinstance(self.free_cancellation_until, Unset):
            free_cancellation_until = UNSET
        elif isinstance(self.free_cancellation_until, datetime.datetime):
            free_cancellation_until = self.free_cancellation_until.isoformat()
        else:
            free_cancellation_until = self.free_cancellation_until

        rate_plan: dict[str, Any] | None | Unset
        if isinstance(self.rate_plan, Unset):
            rate_plan = UNSET
        elif isinstance(self.rate_plan, ReservationFinancialsRatePlanType0):
            rate_plan = self.rate_plan.to_dict()
        else:
            rate_plan = self.rate_plan

        host: dict[str, Any] | Unset = UNSET
        if not isinstance(self.host, Unset):
            host = self.host.to_dict()

        guest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guest, Unset):
            guest = self.guest.to_dict()

        card_status: None | str | Unset
        if isinstance(self.card_status, Unset):
            card_status = UNSET
        elif isinstance(self.card_status, ReservationFinancialsCardStatusType1):
            card_status = self.card_status.value
        elif isinstance(self.card_status, ReservationFinancialsCardStatusType2Type1):
            card_status = self.card_status.value
        elif isinstance(self.card_status, ReservationFinancialsCardStatusType3Type1):
            card_status = self.card_status.value
        else:
            card_status = self.card_status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if total_price is not UNSET:
            field_dict["totalPrice"] = total_price
        if currency is not UNSET:
            field_dict["currency"] = currency
        if payment_status is not UNSET:
            field_dict["paymentStatus"] = payment_status
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if free_cancellation_until is not UNSET:
            field_dict["freeCancellationUntil"] = free_cancellation_until
        if rate_plan is not UNSET:
            field_dict["ratePlan"] = rate_plan
        if host is not UNSET:
            field_dict["host"] = host
        if guest is not UNSET:
            field_dict["guest"] = guest
        if card_status is not UNSET:
            field_dict["cardStatus"] = card_status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_financials_rate_plan_type_0 import ReservationFinancialsRatePlanType0
        from ..models.reservation_guest_financials import ReservationGuestFinancials
        from ..models.reservation_host_financials import ReservationHostFinancials
        d = dict(src_dict)
        def _parse_total_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_price = _parse_total_price(d.pop("totalPrice", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_payment_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_status = _parse_payment_status(d.pop("paymentStatus", UNSET))


        cancellation_policy = d.pop("cancellationPolicy", UNSET)

        def _parse_free_cancellation_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                free_cancellation_until_type_0 = isoparse(data)



                return free_cancellation_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        free_cancellation_until = _parse_free_cancellation_until(d.pop("freeCancellationUntil", UNSET))


        def _parse_rate_plan(data: object) -> None | ReservationFinancialsRatePlanType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rate_plan_type_0 = ReservationFinancialsRatePlanType0.from_dict(data)



                return rate_plan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationFinancialsRatePlanType0 | Unset, data)

        rate_plan = _parse_rate_plan(d.pop("ratePlan", UNSET))


        _host = d.pop("host", UNSET)
        host: ReservationHostFinancials | Unset
        if isinstance(_host,  Unset):
            host = UNSET
        else:
            host = ReservationHostFinancials.from_dict(_host)




        _guest = d.pop("guest", UNSET)
        guest: ReservationGuestFinancials | Unset
        if isinstance(_guest,  Unset):
            guest = UNSET
        else:
            guest = ReservationGuestFinancials.from_dict(_guest)




        def _parse_card_status(data: object) -> None | ReservationFinancialsCardStatusType1 | ReservationFinancialsCardStatusType2Type1 | ReservationFinancialsCardStatusType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                card_status_type_1 = ReservationFinancialsCardStatusType1(data)



                return card_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                card_status_type_2_type_1 = ReservationFinancialsCardStatusType2Type1(data)



                return card_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                card_status_type_3_type_1 = ReservationFinancialsCardStatusType3Type1(data)



                return card_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationFinancialsCardStatusType1 | ReservationFinancialsCardStatusType2Type1 | ReservationFinancialsCardStatusType3Type1 | Unset, data)

        card_status = _parse_card_status(d.pop("cardStatus", UNSET))


        reservation_financials = cls(
            total_price=total_price,
            currency=currency,
            payment_status=payment_status,
            cancellation_policy=cancellation_policy,
            free_cancellation_until=free_cancellation_until,
            rate_plan=rate_plan,
            host=host,
            guest=guest,
            card_status=card_status,
        )


        reservation_financials.additional_properties = d
        return reservation_financials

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
