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






T = TypeVar("T", bound="TransactionDetailsAirbnbType0")



@_attrs_define
class TransactionDetailsAirbnbType0:
    """ Airbnb settlement-ledger fields (as `GET /v1/channels/airbnb/transactions` served them).

        Attributes:
            transaction_id (str | Unset): The line's id on the Airbnb ledger: the payout id for a payout,
                `<payoutId>:<type>:<confirmationCode>:<n>` for a line. Example: M-HQLLNSWKUWK7R:reservation:HMRQ8FC4YN:1.
            account_name (None | str | Unset):
            airbnb_listing_id (None | str | Unset): Airbnb listing id (`listingId` on the row is the Repull listing).
            listing_name (None | str | Unset):
            guest_name (None | str | Unset):
            nights (int | None | Unset):
            reservation_start_date (datetime.date | None | Unset):
            description (None | str | Unset): Airbnb's description: the stay dates, the resolution, or on a payout the
                payout method.
            reference (None | str | Unset): The resolution id on resolution payouts and adjustments.
            line_index (int | None | Unset): Position within the payout, from 1. Null on the payout row, unpaid lines, and
                history Repull read before its own ledger.
            payout_id_synthetic (bool | Unset): `true` when Airbnb sent no payout id (a payout netting to $0.00) and Repull
                derived a stable one.
            gross_amount (float | None | Unset): Before Airbnb's host service fee: `amount - hostServiceFee`. Example:
                48.05.
            host_service_fee (float | None | Unset): Airbnb's host service fee, as a deduction (negative). Already taken out
                of `amount`. Example: -7.45.
            cleaning_fee (float | None | Unset): Cleaning fee included in the line's gross.
            unavailable_fields (list[str] | Unset): What Airbnb's transaction history does not carry: `taxes` (those Airbnb
                remits itself), `guest_paid_total`, `original_transaction_id`, `currency_conversion`, `management_fee`.
     """

    transaction_id: str | Unset = UNSET
    account_name: None | str | Unset = UNSET
    airbnb_listing_id: None | str | Unset = UNSET
    listing_name: None | str | Unset = UNSET
    guest_name: None | str | Unset = UNSET
    nights: int | None | Unset = UNSET
    reservation_start_date: datetime.date | None | Unset = UNSET
    description: None | str | Unset = UNSET
    reference: None | str | Unset = UNSET
    line_index: int | None | Unset = UNSET
    payout_id_synthetic: bool | Unset = UNSET
    gross_amount: float | None | Unset = UNSET
    host_service_fee: float | None | Unset = UNSET
    cleaning_fee: float | None | Unset = UNSET
    unavailable_fields: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        transaction_id = self.transaction_id

        account_name: None | str | Unset
        if isinstance(self.account_name, Unset):
            account_name = UNSET
        else:
            account_name = self.account_name

        airbnb_listing_id: None | str | Unset
        if isinstance(self.airbnb_listing_id, Unset):
            airbnb_listing_id = UNSET
        else:
            airbnb_listing_id = self.airbnb_listing_id

        listing_name: None | str | Unset
        if isinstance(self.listing_name, Unset):
            listing_name = UNSET
        else:
            listing_name = self.listing_name

        guest_name: None | str | Unset
        if isinstance(self.guest_name, Unset):
            guest_name = UNSET
        else:
            guest_name = self.guest_name

        nights: int | None | Unset
        if isinstance(self.nights, Unset):
            nights = UNSET
        else:
            nights = self.nights

        reservation_start_date: None | str | Unset
        if isinstance(self.reservation_start_date, Unset):
            reservation_start_date = UNSET
        elif isinstance(self.reservation_start_date, datetime.date):
            reservation_start_date = self.reservation_start_date.isoformat()
        else:
            reservation_start_date = self.reservation_start_date

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        line_index: int | None | Unset
        if isinstance(self.line_index, Unset):
            line_index = UNSET
        else:
            line_index = self.line_index

        payout_id_synthetic = self.payout_id_synthetic

        gross_amount: float | None | Unset
        if isinstance(self.gross_amount, Unset):
            gross_amount = UNSET
        else:
            gross_amount = self.gross_amount

        host_service_fee: float | None | Unset
        if isinstance(self.host_service_fee, Unset):
            host_service_fee = UNSET
        else:
            host_service_fee = self.host_service_fee

        cleaning_fee: float | None | Unset
        if isinstance(self.cleaning_fee, Unset):
            cleaning_fee = UNSET
        else:
            cleaning_fee = self.cleaning_fee

        unavailable_fields: list[str] | Unset = UNSET
        if not isinstance(self.unavailable_fields, Unset):
            unavailable_fields = self.unavailable_fields




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if transaction_id is not UNSET:
            field_dict["transactionId"] = transaction_id
        if account_name is not UNSET:
            field_dict["accountName"] = account_name
        if airbnb_listing_id is not UNSET:
            field_dict["airbnbListingId"] = airbnb_listing_id
        if listing_name is not UNSET:
            field_dict["listingName"] = listing_name
        if guest_name is not UNSET:
            field_dict["guestName"] = guest_name
        if nights is not UNSET:
            field_dict["nights"] = nights
        if reservation_start_date is not UNSET:
            field_dict["reservationStartDate"] = reservation_start_date
        if description is not UNSET:
            field_dict["description"] = description
        if reference is not UNSET:
            field_dict["reference"] = reference
        if line_index is not UNSET:
            field_dict["lineIndex"] = line_index
        if payout_id_synthetic is not UNSET:
            field_dict["payoutIdSynthetic"] = payout_id_synthetic
        if gross_amount is not UNSET:
            field_dict["grossAmount"] = gross_amount
        if host_service_fee is not UNSET:
            field_dict["hostServiceFee"] = host_service_fee
        if cleaning_fee is not UNSET:
            field_dict["cleaningFee"] = cleaning_fee
        if unavailable_fields is not UNSET:
            field_dict["unavailableFields"] = unavailable_fields

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        transaction_id = d.pop("transactionId", UNSET)

        def _parse_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_name = _parse_account_name(d.pop("accountName", UNSET))


        def _parse_airbnb_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        airbnb_listing_id = _parse_airbnb_listing_id(d.pop("airbnbListingId", UNSET))


        def _parse_listing_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_name = _parse_listing_name(d.pop("listingName", UNSET))


        def _parse_guest_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guest_name = _parse_guest_name(d.pop("guestName", UNSET))


        def _parse_nights(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        nights = _parse_nights(d.pop("nights", UNSET))


        def _parse_reservation_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reservation_start_date_type_0 = isoparse(data).date()



                return reservation_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        reservation_start_date = _parse_reservation_start_date(d.pop("reservationStartDate", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


        def _parse_line_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        line_index = _parse_line_index(d.pop("lineIndex", UNSET))


        payout_id_synthetic = d.pop("payoutIdSynthetic", UNSET)

        def _parse_gross_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gross_amount = _parse_gross_amount(d.pop("grossAmount", UNSET))


        def _parse_host_service_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        host_service_fee = _parse_host_service_fee(d.pop("hostServiceFee", UNSET))


        def _parse_cleaning_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cleaning_fee = _parse_cleaning_fee(d.pop("cleaningFee", UNSET))


        unavailable_fields = cast(list[str], d.pop("unavailableFields", UNSET))


        transaction_details_airbnb_type_0 = cls(
            transaction_id=transaction_id,
            account_name=account_name,
            airbnb_listing_id=airbnb_listing_id,
            listing_name=listing_name,
            guest_name=guest_name,
            nights=nights,
            reservation_start_date=reservation_start_date,
            description=description,
            reference=reference,
            line_index=line_index,
            payout_id_synthetic=payout_id_synthetic,
            gross_amount=gross_amount,
            host_service_fee=host_service_fee,
            cleaning_fee=cleaning_fee,
            unavailable_fields=unavailable_fields,
        )


        transaction_details_airbnb_type_0.additional_properties = d
        return transaction_details_airbnb_type_0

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
