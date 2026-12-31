from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_pending_reason import ReservationPendingReason
from ..models.reservation_platform_type_1 import ReservationPlatformType1
from ..models.reservation_platform_type_2_type_1 import ReservationPlatformType2Type1
from ..models.reservation_platform_type_3_type_1 import ReservationPlatformType3Type1
from ..models.reservation_source_type_1 import ReservationSourceType1
from ..models.reservation_source_type_2_type_1 import ReservationSourceType2Type1
from ..models.reservation_source_type_3_type_1 import ReservationSourceType3Type1
from ..models.reservation_status import ReservationStatus
from ..models.reservation_status_detail import ReservationStatusDetail
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.import_notice import ImportNotice
  from ..models.record_account_type_0 import RecordAccountType0
  from ..models.reservation_access_code import ReservationAccessCode
  from ..models.reservation_action_capabilities import ReservationActionCapabilities
  from ..models.reservation_booking_rate_plan import ReservationBookingRatePlan
  from ..models.reservation_channel_data_error import ReservationChannelDataError
  from ..models.reservation_channel_details import ReservationChannelDetails
  from ..models.reservation_extra_beds import ReservationExtraBeds
  from ..models.reservation_financials import ReservationFinancials
  from ..models.reservation_guest_details import ReservationGuestDetails
  from ..models.reservation_occupancy import ReservationOccupancy
  from ..models.reservation_payment_collection import ReservationPaymentCollection
  from ..models.reservation_primary_guest import ReservationPrimaryGuest
  from ..models.reservation_promotion import ReservationPromotion
  from ..models.reservation_sales_channel import ReservationSalesChannel
  from ..models.reservation_unit_type_0 import ReservationUnitType0
  from ..models.vault_card import VaultCard





T = TypeVar("T", bound="GetReservationResponse200")



@_attrs_define
class GetReservationResponse200:
    """ 
        Attributes:
            id (str): Internal Repull reservation ID
            listing_id (str): Internal Repull listing ID this reservation is on.
            check_in (datetime.date):  Example: 2026-04-15.
            check_out (datetime.date):  Example: 2026-04-20.
            status (ReservationStatus): Lifecycle status. The API normalises a multi-decade internal taxonomy down to these
                four buckets, so the value you receive is always one of the enum constants. `completed` is derived from
                `checkOut < today`. A `pending` booking request the channel already let lapse — Airbnb, Vrbo and Booking.com
                expire an unanswered request 24 hours after the guest asks, Booking.com gives the guest 24 hours to book an
                inquiry the host approved, and no request can be answered once its check-in has passed — is reported as
                `cancelled` with `statusDetail: "request_expired"`, even when the channel never told us. Every `cancelled`
                reservation says how it ended in `statusDetail` when the channel tells us. Example: confirmed.
            confirmation_code (str): Channel-side confirmation code (Airbnb HMxxx, Booking.com numeric, etc.). Example:
                HMXYZ123.
            created_at (datetime.datetime): When the reservation row was created in Repull (not the booking-on-channel
                timestamp).
            updated_at (datetime.datetime): Last time this reservation was modified (dates, status, price, or guest
                details). Advances on every amendment or cancellation — poll or compare this value to reconcile changes instead
                of fingerprinting individual fields.
            account (None | RecordAccountType0 | Unset): The connected account this reservation belongs to. On the list and
                on `GET /v1/reservations/{id}`, resolved the same way for every platform. Null when it cannot be resolved.
            channel_data (Any | Unset): Only with `?include=channel_data`. The booking as its channel describes it, from the
                same read as the channel's own endpoint: Airbnb — `GET /v1/channels/airbnb/reservations/{code}` (on the list: a
                row of `GET /v1/channels/airbnb/reservations`); Booking.com — the reservation as Booking.com returns it (detail
                only, read live); tiket.com — the rows of `GET /v1/channels/tiket/reservations`; Vrbo / Expedia — their live
                view (detail only). `null` for a direct booking, a stay that came through a PMS, or (on the list) a channel read
                live.
            channel_data_error (ReservationChannelDataError | Unset): Only with `?include=channel_data`, when the channel
                could not be read live: why `channelData` is null. The reservation itself is unaffected.
            listing_name (None | str | Unset): Name of the listing this reservation is on, so a report or message can name
                it without a second lookup. Example: Lakeside Cabin.
            guest_id (str | Unset): DEPRECATED — use `primaryGuest.id`. Internal Repull guest ID. Kept populated for back-
                compat.
            check_in_time (None | str | Unset): Local check-in time for this stay, `HH:MM` on a 24-hour clock in the
                **property's own timezone** — not UTC. Usually inherited from the listing policy, overridden per reservation
                where an early check-in was agreed. `null` when unknown. This is the same field `PATCH /v1/reservations/{id}`
                writes. Example: 16:00.
            check_out_time (None | str | Unset): Local check-out time for this stay, `HH:MM` on a 24-hour clock in the
                property's own timezone. Pair with `checkOut` to schedule the turnover clean. `null` when unknown. This is the
                same field `PATCH /v1/reservations/{id}` writes. Example: 10:00.
            guest_notes (None | str | Unset): What the guest wrote with the booking, as the channel sent it. Booking.com
                puts the estimated arrival time and special requests here; on a Booking.com Request to Book (or inquiry) it is
                the message the guest asked with. Free text, never parsed. `null` when the guest left none. Example: Approximate
                time of arrival: between 15:00 and 16:00.
            conversation_id (None | str | Unset): The conversation with this guest — pass it to `GET /v1/conversations/{id}`
                and `/v1/conversations/{id}/messages`. It is the same conversation from inquiry through pre-approval to the
                confirmed booking, and the same id the message webhooks carry, so a booking links straight to the messages that
                led to it. `null` when the channel has no conversation for this booking. Example: 9870001.
            external_thread_id (None | str | Unset): The channel's own id for that conversation (Airbnb thread id,
                Booking.com conversation id, …). `null` when there is none. Example: 2680544213.
            inquiry_id (None | str | Unset): The inquiry this booking came from (`GET /v1/inquiries`), when the guest asked
                before booking. When an inquiry turns into a booking, `inquiry.updated` fires with `status: "booked"` and this
                reservation's id. `null` for bookings with no inquiry. Example: 987001.
            status_detail (ReservationStatusDetail | Unset): On a `cancelled` reservation: how it ended. `no_show` — the
                host reported a no-show (`POST /v1/reservations/{id}/no-show`); Booking.com released the room and the booking
                cannot change any more. `cancelled_invalid_card` — the booking was cancelled because the guest's card was
                invalid (`POST /v1/reservations/{id}/invalid-card` with `cancel: true`). `request_expired` — a booking request
                nobody answered in time (the channel's 24-hour window passed — Airbnb, Vrbo, Booking.com — or the check-in did),
                whether the channel reported it or we derived it. `declined` — the host declined the request. `request_voided` —
                the request was withdrawn or voided before anyone answered it. `verification_failed` — the guest failed Airbnb's
                identity verification. `hold_voided` — Airbnb voided a booking it was holding for the guest's payment or
                verification. `cancelled_by_guest` / `cancelled_by_host` / `cancelled_by_platform` — a booking cancelled by that
                party (`platform` is the channel itself, e.g. Airbnb support). Matches what the webhooks report for the same
                change. Absent on every other status, and on a cancellation whose channel gives no reason. Example: declined.
            pending_reason (ReservationPendingReason | Unset): Why a `pending` reservation is pending — who has to act next.
                `host_approval`: a booking request the host must accept or decline (see `respondBy`). `guest_payment`: Airbnb is
                waiting for the guest to pay, or the host approved a Booking.com inquiry and the guest has 24 hours to book (it
                reads `cancelled` / `request_expired` after that). `guest_verification`: Airbnb is holding the booking while the
                guest completes identity verification. The last two need no action from the host, and no `respondBy` is reported
                for them. Present only while `status` is `pending`; when it changes you receive `reservation.updated` with the
                previous raw status in `previousAttributes.status`, even if `status` stays `pending`. Example:
                guest_verification.
            respond_by (datetime.datetime | Unset): On a `pending` Airbnb, Vrbo or Booking.com booking request
                (`pendingReason: host_approval`) that can still be answered: when it lapses (24 hours after the guest asked; on
                Booking.com, Booking's own request time). Accept or decline before then with `POST /v1/reservations/{id}/accept`
                / `/decline`. Absent on every other reservation, including bookings held for the guest's payment or verification
                — those have no host deadline. Example: 2026-09-23T09:00:00.000Z.
            source (None | ReservationSourceType1 | ReservationSourceType2Type1 | ReservationSourceType3Type1 | Unset):
                Booking source / channel. Lowercase. May be null on legacy rows. Booking.com reservations are `booking`.
                Canonical name as of 2026-05; `platform` is kept as an alias. Example: airbnb.
            platform (None | ReservationPlatformType1 | ReservationPlatformType2Type1 | ReservationPlatformType3Type1 |
                Unset): DEPRECATED alias for `source`. Same value, kept for back-compat. Example: airbnb.
            unit (None | ReservationUnitType0 | Unset): The unit the stay is on: the room assigned by a hotel-model PMS
                (Mews, Cloudbeds) where the listing is a room type, or the unit of a Guesty multi-unit listing (the stay's
                `listingId` is then that unit's own listing). Matches the listing's `units[].id` and the per-night `units` on
                availability. `null` when no unit is assigned yet, and for every listing that is a single home.
            pms_reservation_id (None | str | Unset): The PMS's own id for this reservation (for example Guesty's reservation
                `_id`), so you can look it up in the PMS. `null` when the reservation did not come from a PMS. Example:
                6a0374cd5eeb88f1381f9ac1.
            access_codes (list[ReservationAccessCode] | None | Unset): Door codes for the stay from the PMS's lock manager
                (today: Guesty Locks Manager), refreshed about every 30 minutes for stays checking in within 14 days that have
                not checked out. `null` when the reservation's codes are not read from a PMS. `[]` when they are and there is
                none yet, and for a cancelled stay.
            suggested_door_code (str | Unset): Airbnb reservations only, when Airbnb sends it: the door code Airbnb suggests
                — the last 4 digits of the booker's verified phone number, or random digits when there is none. Use it instead
                of deriving a code from the guest's phone, which Airbnb no longer shares. Omitted on every other reservation.
                Example: 5446.
            channel_details (ReservationChannelDetails | Unset): Airbnb reservations only: what Airbnb-specific programs
                applied to the booking. Omitted on every other reservation.
            primary_guest (ReservationPrimaryGuest | Unset): Inline guest summary resolved by JOIN-ing the `guests` table.
                Populated for every reservation that has a linked guest row; OMITTED entirely (not null) for owner-blocks / pre-
                arrival rows / partial-sync gaps. Always optional-chain in SDK consumers.
            occupancy (ReservationOccupancy | Unset): Normalized guest counts for the stay. Mirrors the legacy
                `guestDetails.numberOf*` fields under canonical short names. Omitted when no count fields are present on the
                reservation.
            financials (ReservationFinancials | Unset): Normalized money block. `totalPrice` is a `number` (NOT a decimal-
                as-string) — the legacy top-level `totalPrice` string field is kept on the parent for back-compat but is
                deprecated. `totalPrice` is the GUEST-side stay total (what the guest paid), NOT the host payout.

                The full host/guest breakdown — accommodation subtotal, discounts, cleaning and other guest fees, channel
                service fees split host/guest, tax lines, and the expected host payout — is served inline under `host` and
                `guest` for EVERY channel. (Earlier versions of this spec sent you to `GET /v1/channels/airbnb/transactions` for
                the host payout; that endpoint is Airbnb-only and is no longer the place to look for a reservation's financials.
                It remains useful for settlement-level detail — actual payout dates and settlement status — which the
                reservation record does not carry.)

                Not yet served here: individual guest **payment records** (charges, refunds, schedules) and post-booking
                **adjustments** — neither is stored on the reservation breakdown.
            total_price (str | Unset): DEPRECATED — use `financials.totalPrice` (a number). Decimal-as-string (precision 10,
                scale 2) kept for back-compat. Example: 1250.00.
            currency (str | Unset): DEPRECATED — use `financials.currency`. ISO 4217 currency code. Example: USD.
            guest_details (ReservationGuestDetails | Unset): DEPRECATED — use `occupancy` for normalized counts and
                `primaryGuest` for guest identity. Raw guest details from the source channel; shape varies by platform.
            booked_at (datetime.datetime | None | Unset): When the booking was made on the source channel (when reported by
                the channel).
            guest_name (None | str | Unset): Pre-resolved display name (`firstName lastName`) from the joined guest row.
                Undefined when no first name is available.
            rate_plan (None | ReservationBookingRatePlan | Unset): The rate plan the booking was sold on, with what it
                includes. `null` when the channel did not state it. Filled for Booking.com reservations that carry their rate
                plan (`benefits` is then `[]`), and whenever the channel stated a meal plan (`mealPlan`: Booking.com, Expedia,
                bookings through Cloudbeds) — then `id` and `name` may be null. `financials.ratePlan` keeps serving the id and
                name.
            sales_channel (None | ReservationSalesChannel | Unset): The channel's own sales sub-channel the booking came
                through (e.g. its mobile app). Not the platform — that is `source`. `null` when the channel does not report one.
            promotions (list[ReservationPromotion] | Unset): Promotions the channel applied to the booking. `[]` when none
                were applied or the channel does not report them. For the discount amounts see `financials.host.discounts`.
            extra_beds (None | ReservationExtraBeds | Unset): Extra beds booked with the stay, and their charge. `null` when
                none were booked or the channel does not report them.
            special_requests (list[str] | Unset): The guest's special requests as separate items (e.g. `Non-smoking room`,
                `Late check-in`), when the channel sends them as a list. `[]` otherwise. Free-text remarks stay in `guestNotes`.
                Example: ['Non-smoking room', 'Late check-in'].
            payment_collection (None | ReservationPaymentCollection | Unset): Who collects the guest's payment, and the
                virtual card the channel pays with. Filled for Expedia reservations paid by an Expedia virtual card (Expedia
                Collect → `channel` with the card's summary; the full card is at `virtualCard.detailsUrl`) and Booking.com
                reservations (Payments by Booking.com or a virtual card → `channel`; paid to the property → `property`; a
                virtual card's fields are `null` when Booking.com did not share its details). `null` when the channel did not
                state it.
            card (None | Unset | VaultCard): Only for workspaces with the card vault on (`PATCH /v1/workspace/settings`);
                absent otherwise. The card stored on the reservation, masked, with its token: show it once with `POST
                /v1/cards/{token}/reveal`, wipe it with `DELETE /v1/cards/{token}`. Never the number or security code. `null`
                when the reservation has no stored card.
            capabilities (ReservationActionCapabilities | Unset): What the reservation actions can do on this reservation
                right now, so an app shows the right actions instead of learning from a `422` or `409`. Only on `GET
                /v1/reservations/{id}` (not on list rows or webhooks). The flags are booleans; for the actions a channel only
                takes inside a time window, `windows` carries that window under the same name, so an app can say when an action
                opens or closes. The channel still decides: a refusal comes back as `422 channel_rejected` with its reason.

                Booking.com reports need the official Booking.com connection (not an Extranet login). Booking.com's windows, in
                the property's time zone: no-show from 00:00 on the check-in date until 48 hours after the check-out date;
                invalid card from the booking until 00:00 on the check-in date; stay change from 00:00 on the check-in date;
                guest misconduct from the check-in date until 7 days after the check-out date. Expedia: no-show from 00:00 on
                the check-in date. Example: {'canAccept': False, 'canDecline': False, 'canCancel': False, 'canReportNoShow':
                True, 'canReportInvalidCard': False, 'canChangeStay': True, 'canReportMisconduct': True, 'windows':
                {'canReportNoShow': {'from': '2026-12-19T23:00:00.000Z', 'until': '2026-12-24T23:00:00.000Z'},
                'canReportInvalidCard': {'from': '2026-11-01T10:00:00.000Z', 'until': '2026-12-19T23:00:00.000Z'},
                'canChangeStay': {'from': '2026-12-19T23:00:00.000Z', 'until': None}, 'canReportMisconduct': {'from':
                '2026-12-19T23:00:00.000Z', 'until': '2026-12-29T23:00:00.000Z'}}}.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    id: str
    listing_id: str
    check_in: datetime.date
    check_out: datetime.date
    status: ReservationStatus
    confirmation_code: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    account: None | RecordAccountType0 | Unset = UNSET
    channel_data: Any | Unset = UNSET
    channel_data_error: ReservationChannelDataError | Unset = UNSET
    listing_name: None | str | Unset = UNSET
    guest_id: str | Unset = UNSET
    check_in_time: None | str | Unset = UNSET
    check_out_time: None | str | Unset = UNSET
    guest_notes: None | str | Unset = UNSET
    conversation_id: None | str | Unset = UNSET
    external_thread_id: None | str | Unset = UNSET
    inquiry_id: None | str | Unset = UNSET
    status_detail: ReservationStatusDetail | Unset = UNSET
    pending_reason: ReservationPendingReason | Unset = UNSET
    respond_by: datetime.datetime | Unset = UNSET
    source: None | ReservationSourceType1 | ReservationSourceType2Type1 | ReservationSourceType3Type1 | Unset = UNSET
    platform: None | ReservationPlatformType1 | ReservationPlatformType2Type1 | ReservationPlatformType3Type1 | Unset = UNSET
    unit: None | ReservationUnitType0 | Unset = UNSET
    pms_reservation_id: None | str | Unset = UNSET
    access_codes: list[ReservationAccessCode] | None | Unset = UNSET
    suggested_door_code: str | Unset = UNSET
    channel_details: ReservationChannelDetails | Unset = UNSET
    primary_guest: ReservationPrimaryGuest | Unset = UNSET
    occupancy: ReservationOccupancy | Unset = UNSET
    financials: ReservationFinancials | Unset = UNSET
    total_price: str | Unset = UNSET
    currency: str | Unset = UNSET
    guest_details: ReservationGuestDetails | Unset = UNSET
    booked_at: datetime.datetime | None | Unset = UNSET
    guest_name: None | str | Unset = UNSET
    rate_plan: None | ReservationBookingRatePlan | Unset = UNSET
    sales_channel: None | ReservationSalesChannel | Unset = UNSET
    promotions: list[ReservationPromotion] | Unset = UNSET
    extra_beds: None | ReservationExtraBeds | Unset = UNSET
    special_requests: list[str] | Unset = UNSET
    payment_collection: None | ReservationPaymentCollection | Unset = UNSET
    card: None | Unset | VaultCard = UNSET
    capabilities: ReservationActionCapabilities | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_notice import ImportNotice
        from ..models.record_account_type_0 import RecordAccountType0
        from ..models.reservation_access_code import ReservationAccessCode
        from ..models.reservation_action_capabilities import ReservationActionCapabilities
        from ..models.reservation_booking_rate_plan import ReservationBookingRatePlan
        from ..models.reservation_channel_data_error import ReservationChannelDataError
        from ..models.reservation_channel_details import ReservationChannelDetails
        from ..models.reservation_extra_beds import ReservationExtraBeds
        from ..models.reservation_financials import ReservationFinancials
        from ..models.reservation_guest_details import ReservationGuestDetails
        from ..models.reservation_occupancy import ReservationOccupancy
        from ..models.reservation_payment_collection import ReservationPaymentCollection
        from ..models.reservation_primary_guest import ReservationPrimaryGuest
        from ..models.reservation_promotion import ReservationPromotion
        from ..models.reservation_sales_channel import ReservationSalesChannel
        from ..models.reservation_unit_type_0 import ReservationUnitType0
        from ..models.vault_card import VaultCard
        id = self.id

        listing_id = self.listing_id

        check_in = self.check_in.isoformat()

        check_out = self.check_out.isoformat()

        status = self.status.value

        confirmation_code = self.confirmation_code

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        account: dict[str, Any] | None | Unset
        if isinstance(self.account, Unset):
            account = UNSET
        elif isinstance(self.account, RecordAccountType0):
            account = self.account.to_dict()
        else:
            account = self.account

        channel_data = self.channel_data

        channel_data_error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channel_data_error, Unset):
            channel_data_error = self.channel_data_error.to_dict()

        listing_name: None | str | Unset
        if isinstance(self.listing_name, Unset):
            listing_name = UNSET
        else:
            listing_name = self.listing_name

        guest_id = self.guest_id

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

        status_detail: str | Unset = UNSET
        if not isinstance(self.status_detail, Unset):
            status_detail = self.status_detail.value


        pending_reason: str | Unset = UNSET
        if not isinstance(self.pending_reason, Unset):
            pending_reason = self.pending_reason.value


        respond_by: str | Unset = UNSET
        if not isinstance(self.respond_by, Unset):
            respond_by = self.respond_by.isoformat()

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, ReservationSourceType1):
            source = self.source.value
        elif isinstance(self.source, ReservationSourceType2Type1):
            source = self.source.value
        elif isinstance(self.source, ReservationSourceType3Type1):
            source = self.source.value
        else:
            source = self.source

        platform: None | str | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        elif isinstance(self.platform, ReservationPlatformType1):
            platform = self.platform.value
        elif isinstance(self.platform, ReservationPlatformType2Type1):
            platform = self.platform.value
        elif isinstance(self.platform, ReservationPlatformType3Type1):
            platform = self.platform.value
        else:
            platform = self.platform

        unit: dict[str, Any] | None | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        elif isinstance(self.unit, ReservationUnitType0):
            unit = self.unit.to_dict()
        else:
            unit = self.unit

        pms_reservation_id: None | str | Unset
        if isinstance(self.pms_reservation_id, Unset):
            pms_reservation_id = UNSET
        else:
            pms_reservation_id = self.pms_reservation_id

        access_codes: list[dict[str, Any]] | None | Unset
        if isinstance(self.access_codes, Unset):
            access_codes = UNSET
        elif isinstance(self.access_codes, list):
            access_codes = []
            for access_codes_type_0_item_data in self.access_codes:
                access_codes_type_0_item = access_codes_type_0_item_data.to_dict()
                access_codes.append(access_codes_type_0_item)


        else:
            access_codes = self.access_codes

        suggested_door_code = self.suggested_door_code

        channel_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channel_details, Unset):
            channel_details = self.channel_details.to_dict()

        primary_guest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.primary_guest, Unset):
            primary_guest = self.primary_guest.to_dict()

        occupancy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.occupancy, Unset):
            occupancy = self.occupancy.to_dict()

        financials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.financials, Unset):
            financials = self.financials.to_dict()

        total_price = self.total_price

        currency = self.currency

        guest_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guest_details, Unset):
            guest_details = self.guest_details.to_dict()

        booked_at: None | str | Unset
        if isinstance(self.booked_at, Unset):
            booked_at = UNSET
        elif isinstance(self.booked_at, datetime.datetime):
            booked_at = self.booked_at.isoformat()
        else:
            booked_at = self.booked_at

        guest_name: None | str | Unset
        if isinstance(self.guest_name, Unset):
            guest_name = UNSET
        else:
            guest_name = self.guest_name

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

        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "listingId": listing_id,
            "checkIn": check_in,
            "checkOut": check_out,
            "status": status,
            "confirmationCode": confirmation_code,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if account is not UNSET:
            field_dict["account"] = account
        if channel_data is not UNSET:
            field_dict["channelData"] = channel_data
        if channel_data_error is not UNSET:
            field_dict["channelDataError"] = channel_data_error
        if listing_name is not UNSET:
            field_dict["listingName"] = listing_name
        if guest_id is not UNSET:
            field_dict["guestId"] = guest_id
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
        if status_detail is not UNSET:
            field_dict["statusDetail"] = status_detail
        if pending_reason is not UNSET:
            field_dict["pendingReason"] = pending_reason
        if respond_by is not UNSET:
            field_dict["respondBy"] = respond_by
        if source is not UNSET:
            field_dict["source"] = source
        if platform is not UNSET:
            field_dict["platform"] = platform
        if unit is not UNSET:
            field_dict["unit"] = unit
        if pms_reservation_id is not UNSET:
            field_dict["pmsReservationId"] = pms_reservation_id
        if access_codes is not UNSET:
            field_dict["accessCodes"] = access_codes
        if suggested_door_code is not UNSET:
            field_dict["suggestedDoorCode"] = suggested_door_code
        if channel_details is not UNSET:
            field_dict["channelDetails"] = channel_details
        if primary_guest is not UNSET:
            field_dict["primaryGuest"] = primary_guest
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if financials is not UNSET:
            field_dict["financials"] = financials
        if total_price is not UNSET:
            field_dict["totalPrice"] = total_price
        if currency is not UNSET:
            field_dict["currency"] = currency
        if guest_details is not UNSET:
            field_dict["guestDetails"] = guest_details
        if booked_at is not UNSET:
            field_dict["bookedAt"] = booked_at
        if guest_name is not UNSET:
            field_dict["guestName"] = guest_name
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
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_notice import ImportNotice
        from ..models.record_account_type_0 import RecordAccountType0
        from ..models.reservation_access_code import ReservationAccessCode
        from ..models.reservation_action_capabilities import ReservationActionCapabilities
        from ..models.reservation_booking_rate_plan import ReservationBookingRatePlan
        from ..models.reservation_channel_data_error import ReservationChannelDataError
        from ..models.reservation_channel_details import ReservationChannelDetails
        from ..models.reservation_extra_beds import ReservationExtraBeds
        from ..models.reservation_financials import ReservationFinancials
        from ..models.reservation_guest_details import ReservationGuestDetails
        from ..models.reservation_occupancy import ReservationOccupancy
        from ..models.reservation_payment_collection import ReservationPaymentCollection
        from ..models.reservation_primary_guest import ReservationPrimaryGuest
        from ..models.reservation_promotion import ReservationPromotion
        from ..models.reservation_sales_channel import ReservationSalesChannel
        from ..models.reservation_unit_type_0 import ReservationUnitType0
        from ..models.vault_card import VaultCard
        d = dict(src_dict)
        id = d.pop("id")

        listing_id = d.pop("listingId")

        check_in = isoparse(d.pop("checkIn")).date()




        check_out = isoparse(d.pop("checkOut")).date()




        status = ReservationStatus(d.pop("status"))




        confirmation_code = d.pop("confirmationCode")

        created_at = isoparse(d.pop("createdAt"))




        updated_at = isoparse(d.pop("updatedAt"))




        def _parse_account(data: object) -> None | RecordAccountType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_record_account_type_0 = RecordAccountType0.from_dict(data)



                return componentsschemas_record_account_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordAccountType0 | Unset, data)

        account = _parse_account(d.pop("account", UNSET))


        channel_data = d.pop("channelData", UNSET)

        _channel_data_error = d.pop("channelDataError", UNSET)
        channel_data_error: ReservationChannelDataError | Unset
        if isinstance(_channel_data_error,  Unset):
            channel_data_error = UNSET
        else:
            channel_data_error = ReservationChannelDataError.from_dict(_channel_data_error)




        def _parse_listing_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_name = _parse_listing_name(d.pop("listingName", UNSET))


        guest_id = d.pop("guestId", UNSET)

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


        _status_detail = d.pop("statusDetail", UNSET)
        status_detail: ReservationStatusDetail | Unset
        if isinstance(_status_detail,  Unset):
            status_detail = UNSET
        else:
            status_detail = ReservationStatusDetail(_status_detail)




        _pending_reason = d.pop("pendingReason", UNSET)
        pending_reason: ReservationPendingReason | Unset
        if isinstance(_pending_reason,  Unset):
            pending_reason = UNSET
        else:
            pending_reason = ReservationPendingReason(_pending_reason)




        _respond_by = d.pop("respondBy", UNSET)
        respond_by: datetime.datetime | Unset
        if isinstance(_respond_by,  Unset):
            respond_by = UNSET
        else:
            respond_by = isoparse(_respond_by)




        def _parse_source(data: object) -> None | ReservationSourceType1 | ReservationSourceType2Type1 | ReservationSourceType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_1 = ReservationSourceType1(data)



                return source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_2_type_1 = ReservationSourceType2Type1(data)



                return source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_3_type_1 = ReservationSourceType3Type1(data)



                return source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationSourceType1 | ReservationSourceType2Type1 | ReservationSourceType3Type1 | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_platform(data: object) -> None | ReservationPlatformType1 | ReservationPlatformType2Type1 | ReservationPlatformType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                platform_type_1 = ReservationPlatformType1(data)



                return platform_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                platform_type_2_type_1 = ReservationPlatformType2Type1(data)



                return platform_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                platform_type_3_type_1 = ReservationPlatformType3Type1(data)



                return platform_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationPlatformType1 | ReservationPlatformType2Type1 | ReservationPlatformType3Type1 | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))


        def _parse_unit(data: object) -> None | ReservationUnitType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_type_0 = ReservationUnitType0.from_dict(data)



                return unit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationUnitType0 | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        def _parse_pms_reservation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pms_reservation_id = _parse_pms_reservation_id(d.pop("pmsReservationId", UNSET))


        def _parse_access_codes(data: object) -> list[ReservationAccessCode] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                access_codes_type_0 = []
                _access_codes_type_0 = data
                for access_codes_type_0_item_data in (_access_codes_type_0):
                    access_codes_type_0_item = ReservationAccessCode.from_dict(access_codes_type_0_item_data)



                    access_codes_type_0.append(access_codes_type_0_item)

                return access_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReservationAccessCode] | None | Unset, data)

        access_codes = _parse_access_codes(d.pop("accessCodes", UNSET))


        suggested_door_code = d.pop("suggestedDoorCode", UNSET)

        _channel_details = d.pop("channelDetails", UNSET)
        channel_details: ReservationChannelDetails | Unset
        if isinstance(_channel_details,  Unset):
            channel_details = UNSET
        else:
            channel_details = ReservationChannelDetails.from_dict(_channel_details)




        _primary_guest = d.pop("primaryGuest", UNSET)
        primary_guest: ReservationPrimaryGuest | Unset
        if isinstance(_primary_guest,  Unset):
            primary_guest = UNSET
        else:
            primary_guest = ReservationPrimaryGuest.from_dict(_primary_guest)




        _occupancy = d.pop("occupancy", UNSET)
        occupancy: ReservationOccupancy | Unset
        if isinstance(_occupancy,  Unset):
            occupancy = UNSET
        else:
            occupancy = ReservationOccupancy.from_dict(_occupancy)




        _financials = d.pop("financials", UNSET)
        financials: ReservationFinancials | Unset
        if isinstance(_financials,  Unset):
            financials = UNSET
        else:
            financials = ReservationFinancials.from_dict(_financials)




        total_price = d.pop("totalPrice", UNSET)

        currency = d.pop("currency", UNSET)

        _guest_details = d.pop("guestDetails", UNSET)
        guest_details: ReservationGuestDetails | Unset
        if isinstance(_guest_details,  Unset):
            guest_details = UNSET
        else:
            guest_details = ReservationGuestDetails.from_dict(_guest_details)




        def _parse_booked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                booked_at_type_0 = isoparse(data)



                return booked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        booked_at = _parse_booked_at(d.pop("bookedAt", UNSET))


        def _parse_guest_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guest_name = _parse_guest_name(d.pop("guestName", UNSET))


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


        _capabilities = d.pop("capabilities", UNSET)
        capabilities: ReservationActionCapabilities | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = ReservationActionCapabilities.from_dict(_capabilities)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_reservation_response_200 = cls(
            id=id,
            listing_id=listing_id,
            check_in=check_in,
            check_out=check_out,
            status=status,
            confirmation_code=confirmation_code,
            created_at=created_at,
            updated_at=updated_at,
            account=account,
            channel_data=channel_data,
            channel_data_error=channel_data_error,
            listing_name=listing_name,
            guest_id=guest_id,
            check_in_time=check_in_time,
            check_out_time=check_out_time,
            guest_notes=guest_notes,
            conversation_id=conversation_id,
            external_thread_id=external_thread_id,
            inquiry_id=inquiry_id,
            status_detail=status_detail,
            pending_reason=pending_reason,
            respond_by=respond_by,
            source=source,
            platform=platform,
            unit=unit,
            pms_reservation_id=pms_reservation_id,
            access_codes=access_codes,
            suggested_door_code=suggested_door_code,
            channel_details=channel_details,
            primary_guest=primary_guest,
            occupancy=occupancy,
            financials=financials,
            total_price=total_price,
            currency=currency,
            guest_details=guest_details,
            booked_at=booked_at,
            guest_name=guest_name,
            rate_plan=rate_plan,
            sales_channel=sales_channel,
            promotions=promotions,
            extra_beds=extra_beds,
            special_requests=special_requests,
            payment_collection=payment_collection,
            card=card,
            capabilities=capabilities,
            import_notice=import_notice,
        )


        get_reservation_response_200.additional_properties = d
        return get_reservation_response_200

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
