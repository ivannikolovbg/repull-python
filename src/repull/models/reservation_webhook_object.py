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
  from ..models.reservation_booking_rate_plan import ReservationBookingRatePlan
  from ..models.reservation_extra_beds import ReservationExtraBeds
  from ..models.reservation_payment_collection import ReservationPaymentCollection
  from ..models.reservation_promotion import ReservationPromotion
  from ..models.reservation_sales_channel import ReservationSalesChannel
  from ..models.reservation_webhook_object_primary_guest import ReservationWebhookObjectPrimaryGuest
  from ..models.vault_card import VaultCard





T = TypeVar("T", bound="ReservationWebhookObject")



@_attrs_define
class ReservationWebhookObject:
    """ Lightweight reservation snapshot delivered as `data.object` on every reservation webhook event. Stable across
    `reservation.created`, `reservation.updated`, and `reservation.cancelled`. Fetch the full reservation via `GET
    /v1/reservations/{id}` if you need pricing, guest contact info, or audit history — those are deliberately omitted to
    keep deliveries small.

    **Stay terms are the one exception to that rule.** `cancellationPolicy`, `checkInTime` and `checkOutTime` ride on
    every delivery, because the decisions they drive — is a refund owed, when can housekeeping turn the unit over — are
    made at the moment the webhook lands, not on a follow-up fetch. They are operational parameters of the booking, not
    contact or payment data. Guest email, payment method and payment reference stay off the snapshot; see `GET
    /v1/reservations/{id}`.

    All three are `null` when the source channel did not supply them. They are never defaulted: a fabricated policy is
    worse than a missing one.

        Attributes:
            id (int): Repull-internal reservation id. Pass to `GET /v1/reservations/{id}`. Example: 900001.
            uid (str): Channel-side confirmation code (Airbnb HM-prefixed, Booking.com numeric, etc.). Stable across the
                lifetime of the reservation. Example: HMEXAMPLE1.
            channel (str): Source channel — `airbnb`, `booking`, `vrbo`, `direct`, `owner`, `mid_stay_clean`, etc. Example:
                airbnb.
            listing_id (int): Repull listing id this reservation is on. Example: 5668.
            customer_id (int): Workspace (customer) id this reservation belongs to. Example: 1.
            checkin_date (datetime.date): Check-in date (local property date, no timezone). Example: 2026-06-10.
            checkout_date (datetime.date): Check-out date (local property date, no timezone). Example: 2026-06-16.
            status (str): Lifecycle status — typically `confirmed`, `cancelled`, `pending`, `inquiry`. Example: confirmed.
            status_detail (str | Unset): On a `cancelled` reservation: how it ended, as `Reservation.statusDetail` —
                including `no_show` (a reported no-show) and `cancelled_invalid_card` (cancelled because the card was invalid).
                Absent otherwise. Example: no_show.
            cancellation_policy (None | str | Unset): Cancellation policy the booking was made under, **verbatim from the
                source channel** — not normalised, because the codes do not mean the same thing across channels.

                - Airbnb, Vrbo, direct and owner bookings carry a named code: `flexible`, `moderate`, `firm_14`,
                `strict_14_with_grace_period`, `better_strict_with_grace_period`, `super_strict_30`, `super_strict_60`,
                `tiered_pricing_non_refundable`, `long_term_flexible`, `flexible_new`.
                - **Booking.com carries its numeric policy id as a string** (`"1"`, `"74"`, `"121"`). It is not self-describing
                — resolve it against the property's policy set on Booking.com.

                `null` when the channel supplied none (iCal-imported bookings, some legacy direct rows). Example: firm_14.
            check_in_time (None | str | Unset): Local check-in time, `HH:MM` on a 24-hour clock in the **property's own
                timezone** — not UTC, and not the subscriber's. Usually inherited from the listing policy, but per-reservation
                where the channel or an agreed early check-in overrides it. `null` when unknown. Example: 16:00.
            check_out_time (None | str | Unset): Local check-out time, `HH:MM` on a 24-hour clock in the property's own
                timezone. Pair it with `checkoutDate` to schedule the turnover. `null` when unknown. Example: 10:00.
            guest_notes (None | str | Unset): What the guest wrote with the booking — on Booking.com, the estimated arrival
                time and special requests, or on a Request to Book the message the guest asked with. Free text. `null` when
                there were none. Example: Approximate time of arrival: between 15:00 and 16:00.
            conversation_id (None | str | Unset): The conversation with this guest — pass it to `GET /v1/conversations/{id}`
                and `/v1/conversations/{id}/messages`. It is the same conversation from inquiry through pre-approval to the
                confirmed booking, and the same id the message webhooks carry, so a booking links straight to the messages that
                led to it. `null` when the channel has no conversation for this booking. Example: 9870001.
            external_thread_id (None | str | Unset): The channel's own id for that conversation (Airbnb thread id,
                Booking.com conversation id, …). `null` when there is none. Example: 2680544213.
            inquiry_id (None | str | Unset): The inquiry this booking came from (`GET /v1/inquiries`), when the guest asked
                before booking. When an inquiry turns into a booking, `inquiry.updated` fires with `status: "booked"` and this
                reservation's id. `null` for bookings with no inquiry. Example: 987001.
            rate_plan (None | ReservationBookingRatePlan | Unset): Same as `ratePlan` on `GET /v1/reservations/{id}`.
            sales_channel (None | ReservationSalesChannel | Unset): Same as `salesChannel` on `GET /v1/reservations/{id}`.
            promotions (list[ReservationPromotion] | Unset): Same as `promotions` on `GET /v1/reservations/{id}`.
            extra_beds (None | ReservationExtraBeds | Unset): Same as `extraBeds` on `GET /v1/reservations/{id}`.
            special_requests (list[str] | Unset): Same as `specialRequests` on `GET /v1/reservations/{id}`.
            payment_collection (None | ReservationPaymentCollection | Unset): Same as `paymentCollection` on `GET
                /v1/reservations/{id}`.
            card (None | Unset | VaultCard): Same as `card` on `GET /v1/reservations/{id}`: only with the card vault on.
            primary_guest (ReservationWebhookObjectPrimaryGuest | Unset): Who booked, as `primaryGuest` on `GET
                /v1/reservations/{id}` but without the guest's email or phone. Omitted when the reservation has no guest. On a
                `reservation.request.*` event it carries what the channel says about the guest, so the host can decide when the
                request lands.
     """

    id: int
    uid: str
    channel: str
    listing_id: int
    customer_id: int
    checkin_date: datetime.date
    checkout_date: datetime.date
    status: str
    status_detail: str | Unset = UNSET
    cancellation_policy: None | str | Unset = UNSET
    check_in_time: None | str | Unset = UNSET
    check_out_time: None | str | Unset = UNSET
    guest_notes: None | str | Unset = UNSET
    conversation_id: None | str | Unset = UNSET
    external_thread_id: None | str | Unset = UNSET
    inquiry_id: None | str | Unset = UNSET
    rate_plan: None | ReservationBookingRatePlan | Unset = UNSET
    sales_channel: None | ReservationSalesChannel | Unset = UNSET
    promotions: list[ReservationPromotion] | Unset = UNSET
    extra_beds: None | ReservationExtraBeds | Unset = UNSET
    special_requests: list[str] | Unset = UNSET
    payment_collection: None | ReservationPaymentCollection | Unset = UNSET
    card: None | Unset | VaultCard = UNSET
    primary_guest: ReservationWebhookObjectPrimaryGuest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_booking_rate_plan import ReservationBookingRatePlan
        from ..models.reservation_extra_beds import ReservationExtraBeds
        from ..models.reservation_payment_collection import ReservationPaymentCollection
        from ..models.reservation_promotion import ReservationPromotion
        from ..models.reservation_sales_channel import ReservationSalesChannel
        from ..models.reservation_webhook_object_primary_guest import ReservationWebhookObjectPrimaryGuest
        from ..models.vault_card import VaultCard
        id = self.id

        uid = self.uid

        channel = self.channel

        listing_id = self.listing_id

        customer_id = self.customer_id

        checkin_date = self.checkin_date.isoformat()

        checkout_date = self.checkout_date.isoformat()

        status = self.status

        status_detail = self.status_detail

        cancellation_policy: None | str | Unset
        if isinstance(self.cancellation_policy, Unset):
            cancellation_policy = UNSET
        else:
            cancellation_policy = self.cancellation_policy

        check_in_time: None | str | Unset
        if isinstance(self.check_in_time, Unset):
            check_in_time = UNSET
        else:
            check_in_time = self.check_in_time

        check_out_time: None | str | Unset
        if isinstance(self.check_out_time, Unset):
            check_out_time = UNSET
        else:
            check_out_time = self.check_out_time

        guest_notes: None | str | Unset
        if isinstance(self.guest_notes, Unset):
            guest_notes = UNSET
        else:
            guest_notes = self.guest_notes

        conversation_id: None | str | Unset
        if isinstance(self.conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = self.conversation_id

        external_thread_id: None | str | Unset
        if isinstance(self.external_thread_id, Unset):
            external_thread_id = UNSET
        else:
            external_thread_id = self.external_thread_id

        inquiry_id: None | str | Unset
        if isinstance(self.inquiry_id, Unset):
            inquiry_id = UNSET
        else:
            inquiry_id = self.inquiry_id

        rate_plan: dict[str, Any] | None | Unset
        if isinstance(self.rate_plan, Unset):
            rate_plan = UNSET
        elif isinstance(self.rate_plan, ReservationBookingRatePlan):
            rate_plan = self.rate_plan.to_dict()
        else:
            rate_plan = self.rate_plan

        sales_channel: dict[str, Any] | None | Unset
        if isinstance(self.sales_channel, Unset):
            sales_channel = UNSET
        elif isinstance(self.sales_channel, ReservationSalesChannel):
            sales_channel = self.sales_channel.to_dict()
        else:
            sales_channel = self.sales_channel

        promotions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.promotions, Unset):
            promotions = []
            for promotions_item_data in self.promotions:
                promotions_item = promotions_item_data.to_dict()
                promotions.append(promotions_item)



        extra_beds: dict[str, Any] | None | Unset
        if isinstance(self.extra_beds, Unset):
            extra_beds = UNSET
        elif isinstance(self.extra_beds, ReservationExtraBeds):
            extra_beds = self.extra_beds.to_dict()
        else:
            extra_beds = self.extra_beds

        special_requests: list[str] | Unset = UNSET
        if not isinstance(self.special_requests, Unset):
            special_requests = self.special_requests



        payment_collection: dict[str, Any] | None | Unset
        if isinstance(self.payment_collection, Unset):
            payment_collection = UNSET
        elif isinstance(self.payment_collection, ReservationPaymentCollection):
            payment_collection = self.payment_collection.to_dict()
        else:
            payment_collection = self.payment_collection

        card: dict[str, Any] | None | Unset
        if isinstance(self.card, Unset):
            card = UNSET
        elif isinstance(self.card, VaultCard):
            card = self.card.to_dict()
        else:
            card = self.card

        primary_guest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.primary_guest, Unset):
            primary_guest = self.primary_guest.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "uid": uid,
            "channel": channel,
            "listingId": listing_id,
            "customerId": customer_id,
            "checkinDate": checkin_date,
            "checkoutDate": checkout_date,
            "status": status,
        })
        if status_detail is not UNSET:
            field_dict["statusDetail"] = status_detail
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if check_in_time is not UNSET:
            field_dict["checkInTime"] = check_in_time
        if check_out_time is not UNSET:
            field_dict["checkOutTime"] = check_out_time
        if guest_notes is not UNSET:
            field_dict["guestNotes"] = guest_notes
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if external_thread_id is not UNSET:
            field_dict["externalThreadId"] = external_thread_id
        if inquiry_id is not UNSET:
            field_dict["inquiryId"] = inquiry_id
        if rate_plan is not UNSET:
            field_dict["ratePlan"] = rate_plan
        if sales_channel is not UNSET:
            field_dict["salesChannel"] = sales_channel
        if promotions is not UNSET:
            field_dict["promotions"] = promotions
        if extra_beds is not UNSET:
            field_dict["extraBeds"] = extra_beds
        if special_requests is not UNSET:
            field_dict["specialRequests"] = special_requests
        if payment_collection is not UNSET:
            field_dict["paymentCollection"] = payment_collection
        if card is not UNSET:
            field_dict["card"] = card
        if primary_guest is not UNSET:
            field_dict["primaryGuest"] = primary_guest

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_booking_rate_plan import ReservationBookingRatePlan
        from ..models.reservation_extra_beds import ReservationExtraBeds
        from ..models.reservation_payment_collection import ReservationPaymentCollection
        from ..models.reservation_promotion import ReservationPromotion
        from ..models.reservation_sales_channel import ReservationSalesChannel
        from ..models.reservation_webhook_object_primary_guest import ReservationWebhookObjectPrimaryGuest
        from ..models.vault_card import VaultCard
        d = dict(src_dict)
        id = d.pop("id")

        uid = d.pop("uid")

        channel = d.pop("channel")

        listing_id = d.pop("listingId")

        customer_id = d.pop("customerId")

        checkin_date = isoparse(d.pop("checkinDate")).date()




        checkout_date = isoparse(d.pop("checkoutDate")).date()




        status = d.pop("status")

        status_detail = d.pop("statusDetail", UNSET)

        def _parse_cancellation_policy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancellation_policy = _parse_cancellation_policy(d.pop("cancellationPolicy", UNSET))


        def _parse_check_in_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_in_time = _parse_check_in_time(d.pop("checkInTime", UNSET))


        def _parse_check_out_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_out_time = _parse_check_out_time(d.pop("checkOutTime", UNSET))


        def _parse_guest_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guest_notes = _parse_guest_notes(d.pop("guestNotes", UNSET))


        def _parse_conversation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        conversation_id = _parse_conversation_id(d.pop("conversationId", UNSET))


        def _parse_external_thread_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_thread_id = _parse_external_thread_id(d.pop("externalThreadId", UNSET))


        def _parse_inquiry_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inquiry_id = _parse_inquiry_id(d.pop("inquiryId", UNSET))


        def _parse_rate_plan(data: object) -> None | ReservationBookingRatePlan | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rate_plan_type_1 = ReservationBookingRatePlan.from_dict(data)



                return rate_plan_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationBookingRatePlan | Unset, data)

        rate_plan = _parse_rate_plan(d.pop("ratePlan", UNSET))


        def _parse_sales_channel(data: object) -> None | ReservationSalesChannel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sales_channel_type_1 = ReservationSalesChannel.from_dict(data)



                return sales_channel_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationSalesChannel | Unset, data)

        sales_channel = _parse_sales_channel(d.pop("salesChannel", UNSET))


        _promotions = d.pop("promotions", UNSET)
        promotions: list[ReservationPromotion] | Unset = UNSET
        if _promotions is not UNSET:
            promotions = []
            for promotions_item_data in _promotions:
                promotions_item = ReservationPromotion.from_dict(promotions_item_data)



                promotions.append(promotions_item)


        def _parse_extra_beds(data: object) -> None | ReservationExtraBeds | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extra_beds_type_1 = ReservationExtraBeds.from_dict(data)



                return extra_beds_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationExtraBeds | Unset, data)

        extra_beds = _parse_extra_beds(d.pop("extraBeds", UNSET))


        special_requests = cast(list[str], d.pop("specialRequests", UNSET))


        def _parse_payment_collection(data: object) -> None | ReservationPaymentCollection | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_collection_type_1 = ReservationPaymentCollection.from_dict(data)



                return payment_collection_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationPaymentCollection | Unset, data)

        payment_collection = _parse_payment_collection(d.pop("paymentCollection", UNSET))


        def _parse_card(data: object) -> None | Unset | VaultCard:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                card_type_1 = VaultCard.from_dict(data)



                return card_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VaultCard, data)

        card = _parse_card(d.pop("card", UNSET))


        _primary_guest = d.pop("primaryGuest", UNSET)
        primary_guest: ReservationWebhookObjectPrimaryGuest | Unset
        if isinstance(_primary_guest,  Unset):
            primary_guest = UNSET
        else:
            primary_guest = ReservationWebhookObjectPrimaryGuest.from_dict(_primary_guest)




        reservation_webhook_object = cls(
            id=id,
            uid=uid,
            channel=channel,
            listing_id=listing_id,
            customer_id=customer_id,
            checkin_date=checkin_date,
            checkout_date=checkout_date,
            status=status,
            status_detail=status_detail,
            cancellation_policy=cancellation_policy,
            check_in_time=check_in_time,
            check_out_time=check_out_time,
            guest_notes=guest_notes,
            conversation_id=conversation_id,
            external_thread_id=external_thread_id,
            inquiry_id=inquiry_id,
            rate_plan=rate_plan,
            sales_channel=sales_channel,
            promotions=promotions,
            extra_beds=extra_beds,
            special_requests=special_requests,
            payment_collection=payment_collection,
            card=card,
            primary_guest=primary_guest,
        )


        reservation_webhook_object.additional_properties = d
        return reservation_webhook_object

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
