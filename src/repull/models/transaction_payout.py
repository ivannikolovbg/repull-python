from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transaction_payout_statement_unavailable_reason_type_1 import TransactionPayoutStatementUnavailableReasonType1
from ..models.transaction_payout_statement_unavailable_reason_type_2_type_1 import TransactionPayoutStatementUnavailableReasonType2Type1
from ..models.transaction_payout_statement_unavailable_reason_type_3_type_1 import TransactionPayoutStatementUnavailableReasonType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TransactionPayout")



@_attrs_define
class TransactionPayout:
    """ 
        Attributes:
            payout_id (None | str): Reference of the payout this row belongs to. A payout row carries its own reference, so
                a payout and the lines it paid share one value (group on it to reconcile a deposit). Example: gkvDj0Jm9ZaA6IiO.
            payout_date (None | str):
            paid_out_amount (float | None): On a payout row: the net paid out to the host. When an Airbnb payout also paid
                lines on listings inactive in Repull (not served), the sum of the lines served, not the bank transfer. Example:
                18597.12.
            bank_destination (None | str | Unset): Masked destination bank account the payout was sent to (Booking.com
                payouts, from the statement PDF). Null on channels/rows without one. Example: NO***********404.
            statement_url (None | str | Unset): Repull-hosted download link for the original payout statement PDF (the
                authoritative settlement record). Add `?format=csv` for the CSV. Served by `GET /v1/transactions/{id}/statement`
                — no channel session needed. Null when none is stored.
            statement_id (None | str | Unset): The channel's own numeric statement id (Booking.com, e.g. "010747030095").
                Null when none. Example: 010747030095.
            statement_unavailable_reason (None | TransactionPayoutStatementUnavailableReasonType1 |
                TransactionPayoutStatementUnavailableReasonType2Type1 | TransactionPayoutStatementUnavailableReasonType3Type1 |
                Unset): Why `statementUrl` is null although a statement is stored: `covers_inactive_listings` — the statement
                also lists bookings on listings inactive in Repull, and a statement cannot be redacted (`GET
                /v1/transactions/{id}/statement` answers `403 listing_inactive`). Activate those listings to download it. Null
                otherwise.
     """

    payout_id: None | str
    payout_date: None | str
    paid_out_amount: float | None
    bank_destination: None | str | Unset = UNSET
    statement_url: None | str | Unset = UNSET
    statement_id: None | str | Unset = UNSET
    statement_unavailable_reason: None | TransactionPayoutStatementUnavailableReasonType1 | TransactionPayoutStatementUnavailableReasonType2Type1 | TransactionPayoutStatementUnavailableReasonType3Type1 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        payout_id: None | str
        payout_id = self.payout_id

        payout_date: None | str
        payout_date = self.payout_date

        paid_out_amount: float | None
        paid_out_amount = self.paid_out_amount

        bank_destination: None | str | Unset
        if isinstance(self.bank_destination, Unset):
            bank_destination = UNSET
        else:
            bank_destination = self.bank_destination

        statement_url: None | str | Unset
        if isinstance(self.statement_url, Unset):
            statement_url = UNSET
        else:
            statement_url = self.statement_url

        statement_id: None | str | Unset
        if isinstance(self.statement_id, Unset):
            statement_id = UNSET
        else:
            statement_id = self.statement_id

        statement_unavailable_reason: None | str | Unset
        if isinstance(self.statement_unavailable_reason, Unset):
            statement_unavailable_reason = UNSET
        elif isinstance(self.statement_unavailable_reason, TransactionPayoutStatementUnavailableReasonType1):
            statement_unavailable_reason = self.statement_unavailable_reason.value
        elif isinstance(self.statement_unavailable_reason, TransactionPayoutStatementUnavailableReasonType2Type1):
            statement_unavailable_reason = self.statement_unavailable_reason.value
        elif isinstance(self.statement_unavailable_reason, TransactionPayoutStatementUnavailableReasonType3Type1):
            statement_unavailable_reason = self.statement_unavailable_reason.value
        else:
            statement_unavailable_reason = self.statement_unavailable_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "payoutId": payout_id,
            "payoutDate": payout_date,
            "paidOutAmount": paid_out_amount,
        })
        if bank_destination is not UNSET:
            field_dict["bankDestination"] = bank_destination
        if statement_url is not UNSET:
            field_dict["statementUrl"] = statement_url
        if statement_id is not UNSET:
            field_dict["statementId"] = statement_id
        if statement_unavailable_reason is not UNSET:
            field_dict["statementUnavailableReason"] = statement_unavailable_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_payout_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        payout_id = _parse_payout_id(d.pop("payoutId"))


        def _parse_payout_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        payout_date = _parse_payout_date(d.pop("payoutDate"))


        def _parse_paid_out_amount(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        paid_out_amount = _parse_paid_out_amount(d.pop("paidOutAmount"))


        def _parse_bank_destination(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_destination = _parse_bank_destination(d.pop("bankDestination", UNSET))


        def _parse_statement_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        statement_url = _parse_statement_url(d.pop("statementUrl", UNSET))


        def _parse_statement_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        statement_id = _parse_statement_id(d.pop("statementId", UNSET))


        def _parse_statement_unavailable_reason(data: object) -> None | TransactionPayoutStatementUnavailableReasonType1 | TransactionPayoutStatementUnavailableReasonType2Type1 | TransactionPayoutStatementUnavailableReasonType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                statement_unavailable_reason_type_1 = TransactionPayoutStatementUnavailableReasonType1(data)



                return statement_unavailable_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                statement_unavailable_reason_type_2_type_1 = TransactionPayoutStatementUnavailableReasonType2Type1(data)



                return statement_unavailable_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                statement_unavailable_reason_type_3_type_1 = TransactionPayoutStatementUnavailableReasonType3Type1(data)



                return statement_unavailable_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionPayoutStatementUnavailableReasonType1 | TransactionPayoutStatementUnavailableReasonType2Type1 | TransactionPayoutStatementUnavailableReasonType3Type1 | Unset, data)

        statement_unavailable_reason = _parse_statement_unavailable_reason(d.pop("statementUnavailableReason", UNSET))


        transaction_payout = cls(
            payout_id=payout_id,
            payout_date=payout_date,
            paid_out_amount=paid_out_amount,
            bank_destination=bank_destination,
            statement_url=statement_url,
            statement_id=statement_id,
            statement_unavailable_reason=statement_unavailable_reason,
        )


        transaction_payout.additional_properties = d
        return transaction_payout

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
