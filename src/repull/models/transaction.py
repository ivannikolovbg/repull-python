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
  from ..models.record_account_type_0 import RecordAccountType0
  from ..models.transaction_booking_payments_api_type_0 import TransactionBookingPaymentsApiType0
  from ..models.transaction_details import TransactionDetails
  from ..models.transaction_fees import TransactionFees
  from ..models.transaction_payout import TransactionPayout





T = TypeVar("T", bound="Transaction")



@_attrs_define
class Transaction:
    """ One row of the unified transactions & payments ledger: a payout (`isPayout: true`), a line it paid, a reservation
    charge / refund, an unpaid line or an Expedia invoice, on any channel. `platform` is normalized — `booking` is
    Booking.com however the account was connected (never `booking_extranet`). For a payout, `amount` is the net the host
    received, `grossAmount` the guest-paid gross (Booking.com), and `fees` the deductions (commission, payments service
    fee, processing fee). The channel's own fields are in `details`.

        Attributes:
            transaction_id (None | str): Stable id of the transaction. Upsert on it. Airbnb rows: `c<workspace>:<the line's
                Airbnb ledger id>` (the ledger id alone is `details.airbnb.transactionId`); Expedia rows: `expedia:<property
                id>:payment:<id>` / `…:invoice:<number>`. Example: booking_payout_1234567890_bank_transfer.
            platform (None | str): Normalized channel: `airbnb`, `booking` (Booking.com, however connected — never
                `booking_extranet`), `vrbo` or `expedia` (other sources, such as website payments, pass through as stored).
                Example: booking.
            is_payout (bool): `true` when this is money that reached the host (a payout).
            fees (TransactionFees):
            payout (TransactionPayout):
            type_ (None | str | Unset): Transaction type: `Payout`, `Reservation`, `Refund`, …. Example: Payout.
            status (None | str | Unset): Normalized settlement status: `COMPLETED` (paid out), `RELEASED` (Airbnb released
                it and has not paid it out yet — the payout is held or accumulating toward the next one; it becomes `COMPLETED`
                under its payout), `UPCOMING` (not released / scheduled). The stored value passes through when it maps to none.
                Example: COMPLETED.
            date (None | str | Unset): Transaction / payout date: `YYYY-MM-DD`, an ISO timestamp (Airbnb), or Booking.com's
                display form. Example: 27 Aug 2026.
            currency (None | str | Unset):  Example: NOK.
            amount (float | None | Unset): Net amount; for a payout, what the host received. Example: 18597.12.
            gross_amount (float | None | Unset): Guest-paid gross (payouts). Example: 22272.
            confirmation_code (None | str | Unset):  Example: 1234567890.
            reservation_id (None | str | Unset): The Repull reservation id, when the reservation is in the workspace. A
                string, like every id in API responses. Example: 900123.
            listing_id (None | str | Unset): The Repull listing id. A string, like every id in API responses. The channel's
                own listing id is in `details` (e.g. `details.airbnb.airbnbListingId`). Example: 12345.
            on_inactive_listing (bool | Unset): Deprecated: always `false`. Rows on listings inactive in Repull (not billed)
                are never served, so no row is on one. Activate the listings to see their rows.
            collapsed_line_count (int | None | Unset): Deprecated: always `null`. Rows on inactive listings are no longer
                summed into one row.
            synced_at (datetime.datetime | None | Unset):
            account (None | RecordAccountType0 | Unset): The connected account this row belongs to — the same block as on
                reservations and webhooks (Airbnb: the host; Booking.com: the hotel's account; Vrbo: the sign-in; Expedia: the
                Partner Central login, `hotelId` the property). Filter on it with `?account=`. Null when it cannot be resolved.
            details (TransactionDetails | Unset): The channel's own fields for this row: at most one block is set — the
                row's `platform` — and the others are `null`. A row with no channel fields of its own (some Expedia rows) has
                all four `null`. Always present.
            booking_payments_api (None | TransactionBookingPaymentsApiType0 | Unset): Booking.com only: the booking's payout
                and price breakdown as Booking.com's Payments API reports it (read when Booking.com notifies a payout change).
                Null on other channels and for bookings not read yet. Money is in `currency`.
     """

    transaction_id: None | str
    platform: None | str
    is_payout: bool
    fees: TransactionFees
    payout: TransactionPayout
    type_: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    date: None | str | Unset = UNSET
    currency: None | str | Unset = UNSET
    amount: float | None | Unset = UNSET
    gross_amount: float | None | Unset = UNSET
    confirmation_code: None | str | Unset = UNSET
    reservation_id: None | str | Unset = UNSET
    listing_id: None | str | Unset = UNSET
    on_inactive_listing: bool | Unset = UNSET
    collapsed_line_count: int | None | Unset = UNSET
    synced_at: datetime.datetime | None | Unset = UNSET
    account: None | RecordAccountType0 | Unset = UNSET
    details: TransactionDetails | Unset = UNSET
    booking_payments_api: None | TransactionBookingPaymentsApiType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.record_account_type_0 import RecordAccountType0
        from ..models.transaction_booking_payments_api_type_0 import TransactionBookingPaymentsApiType0
        from ..models.transaction_details import TransactionDetails
        from ..models.transaction_fees import TransactionFees
        from ..models.transaction_payout import TransactionPayout
        transaction_id: None | str
        transaction_id = self.transaction_id

        platform: None | str
        platform = self.platform

        is_payout = self.is_payout

        fees = self.fees.to_dict()

        payout = self.payout.to_dict()

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        gross_amount: float | None | Unset
        if isinstance(self.gross_amount, Unset):
            gross_amount = UNSET
        else:
            gross_amount = self.gross_amount

        confirmation_code: None | str | Unset
        if isinstance(self.confirmation_code, Unset):
            confirmation_code = UNSET
        else:
            confirmation_code = self.confirmation_code

        reservation_id: None | str | Unset
        if isinstance(self.reservation_id, Unset):
            reservation_id = UNSET
        else:
            reservation_id = self.reservation_id

        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        on_inactive_listing = self.on_inactive_listing

        collapsed_line_count: int | None | Unset
        if isinstance(self.collapsed_line_count, Unset):
            collapsed_line_count = UNSET
        else:
            collapsed_line_count = self.collapsed_line_count

        synced_at: None | str | Unset
        if isinstance(self.synced_at, Unset):
            synced_at = UNSET
        elif isinstance(self.synced_at, datetime.datetime):
            synced_at = self.synced_at.isoformat()
        else:
            synced_at = self.synced_at

        account: dict[str, Any] | None | Unset
        if isinstance(self.account, Unset):
            account = UNSET
        elif isinstance(self.account, RecordAccountType0):
            account = self.account.to_dict()
        else:
            account = self.account

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        booking_payments_api: dict[str, Any] | None | Unset
        if isinstance(self.booking_payments_api, Unset):
            booking_payments_api = UNSET
        elif isinstance(self.booking_payments_api, TransactionBookingPaymentsApiType0):
            booking_payments_api = self.booking_payments_api.to_dict()
        else:
            booking_payments_api = self.booking_payments_api


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "transactionId": transaction_id,
            "platform": platform,
            "isPayout": is_payout,
            "fees": fees,
            "payout": payout,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if date is not UNSET:
            field_dict["date"] = date
        if currency is not UNSET:
            field_dict["currency"] = currency
        if amount is not UNSET:
            field_dict["amount"] = amount
        if gross_amount is not UNSET:
            field_dict["grossAmount"] = gross_amount
        if confirmation_code is not UNSET:
            field_dict["confirmationCode"] = confirmation_code
        if reservation_id is not UNSET:
            field_dict["reservationId"] = reservation_id
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if on_inactive_listing is not UNSET:
            field_dict["onInactiveListing"] = on_inactive_listing
        if collapsed_line_count is not UNSET:
            field_dict["collapsedLineCount"] = collapsed_line_count
        if synced_at is not UNSET:
            field_dict["syncedAt"] = synced_at
        if account is not UNSET:
            field_dict["account"] = account
        if details is not UNSET:
            field_dict["details"] = details
        if booking_payments_api is not UNSET:
            field_dict["bookingPaymentsApi"] = booking_payments_api

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_account_type_0 import RecordAccountType0
        from ..models.transaction_booking_payments_api_type_0 import TransactionBookingPaymentsApiType0
        from ..models.transaction_details import TransactionDetails
        from ..models.transaction_fees import TransactionFees
        from ..models.transaction_payout import TransactionPayout
        d = dict(src_dict)
        def _parse_transaction_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        transaction_id = _parse_transaction_id(d.pop("transactionId"))


        def _parse_platform(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform = _parse_platform(d.pop("platform"))


        is_payout = d.pop("isPayout")

        fees = TransactionFees.from_dict(d.pop("fees"))




        payout = TransactionPayout.from_dict(d.pop("payout"))




        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date = _parse_date(d.pop("date", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))


        def _parse_gross_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gross_amount = _parse_gross_amount(d.pop("grossAmount", UNSET))


        def _parse_confirmation_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        confirmation_code = _parse_confirmation_code(d.pop("confirmationCode", UNSET))


        def _parse_reservation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reservation_id = _parse_reservation_id(d.pop("reservationId", UNSET))


        def _parse_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))


        on_inactive_listing = d.pop("onInactiveListing", UNSET)

        def _parse_collapsed_line_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        collapsed_line_count = _parse_collapsed_line_count(d.pop("collapsedLineCount", UNSET))


        def _parse_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                synced_at_type_0 = isoparse(data)



                return synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        synced_at = _parse_synced_at(d.pop("syncedAt", UNSET))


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


        _details = d.pop("details", UNSET)
        details: TransactionDetails | Unset
        if isinstance(_details,  Unset):
            details = UNSET
        else:
            details = TransactionDetails.from_dict(_details)




        def _parse_booking_payments_api(data: object) -> None | TransactionBookingPaymentsApiType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                booking_payments_api_type_0 = TransactionBookingPaymentsApiType0.from_dict(data)



                return booking_payments_api_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionBookingPaymentsApiType0 | Unset, data)

        booking_payments_api = _parse_booking_payments_api(d.pop("bookingPaymentsApi", UNSET))


        transaction = cls(
            transaction_id=transaction_id,
            platform=platform,
            is_payout=is_payout,
            fees=fees,
            payout=payout,
            type_=type_,
            status=status,
            date=date,
            currency=currency,
            amount=amount,
            gross_amount=gross_amount,
            confirmation_code=confirmation_code,
            reservation_id=reservation_id,
            listing_id=listing_id,
            on_inactive_listing=on_inactive_listing,
            collapsed_line_count=collapsed_line_count,
            synced_at=synced_at,
            account=account,
            details=details,
            booking_payments_api=booking_payments_api,
        )


        transaction.additional_properties = d
        return transaction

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
