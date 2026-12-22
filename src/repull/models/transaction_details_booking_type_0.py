from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.transaction_details_booking_type_0_payments_api_type_0 import TransactionDetailsBookingType0PaymentsApiType0





T = TypeVar("T", bound="TransactionDetailsBookingType0")



@_attrs_define
class TransactionDetailsBookingType0:
    """ 
        Attributes:
            commission (float | None | Unset): Booking.com commission deducted.
            payment_service_fee (float | None | Unset): Payments by Booking.com service fee deducted.
            processing_fee (float | None | Unset):
            bank_destination (None | str | Unset): Masked bank account the payout was sent to.
            statement_id (None | str | Unset): Booking.com's own statement id.
            payments_api (None | TransactionDetailsBookingType0PaymentsApiType0 | Unset): The same breakdown as the row's
                `bookingPaymentsApi`.
     """

    commission: float | None | Unset = UNSET
    payment_service_fee: float | None | Unset = UNSET
    processing_fee: float | None | Unset = UNSET
    bank_destination: None | str | Unset = UNSET
    statement_id: None | str | Unset = UNSET
    payments_api: None | TransactionDetailsBookingType0PaymentsApiType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transaction_details_booking_type_0_payments_api_type_0 import TransactionDetailsBookingType0PaymentsApiType0
        commission: float | None | Unset
        if isinstance(self.commission, Unset):
            commission = UNSET
        else:
            commission = self.commission

        payment_service_fee: float | None | Unset
        if isinstance(self.payment_service_fee, Unset):
            payment_service_fee = UNSET
        else:
            payment_service_fee = self.payment_service_fee

        processing_fee: float | None | Unset
        if isinstance(self.processing_fee, Unset):
            processing_fee = UNSET
        else:
            processing_fee = self.processing_fee

        bank_destination: None | str | Unset
        if isinstance(self.bank_destination, Unset):
            bank_destination = UNSET
        else:
            bank_destination = self.bank_destination

        statement_id: None | str | Unset
        if isinstance(self.statement_id, Unset):
            statement_id = UNSET
        else:
            statement_id = self.statement_id

        payments_api: dict[str, Any] | None | Unset
        if isinstance(self.payments_api, Unset):
            payments_api = UNSET
        elif isinstance(self.payments_api, TransactionDetailsBookingType0PaymentsApiType0):
            payments_api = self.payments_api.to_dict()
        else:
            payments_api = self.payments_api


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if commission is not UNSET:
            field_dict["commission"] = commission
        if payment_service_fee is not UNSET:
            field_dict["paymentServiceFee"] = payment_service_fee
        if processing_fee is not UNSET:
            field_dict["processingFee"] = processing_fee
        if bank_destination is not UNSET:
            field_dict["bankDestination"] = bank_destination
        if statement_id is not UNSET:
            field_dict["statementId"] = statement_id
        if payments_api is not UNSET:
            field_dict["paymentsApi"] = payments_api

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transaction_details_booking_type_0_payments_api_type_0 import TransactionDetailsBookingType0PaymentsApiType0
        d = dict(src_dict)
        def _parse_commission(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        commission = _parse_commission(d.pop("commission", UNSET))


        def _parse_payment_service_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        payment_service_fee = _parse_payment_service_fee(d.pop("paymentServiceFee", UNSET))


        def _parse_processing_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        processing_fee = _parse_processing_fee(d.pop("processingFee", UNSET))


        def _parse_bank_destination(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_destination = _parse_bank_destination(d.pop("bankDestination", UNSET))


        def _parse_statement_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        statement_id = _parse_statement_id(d.pop("statementId", UNSET))


        def _parse_payments_api(data: object) -> None | TransactionDetailsBookingType0PaymentsApiType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payments_api_type_0 = TransactionDetailsBookingType0PaymentsApiType0.from_dict(data)



                return payments_api_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionDetailsBookingType0PaymentsApiType0 | Unset, data)

        payments_api = _parse_payments_api(d.pop("paymentsApi", UNSET))


        transaction_details_booking_type_0 = cls(
            commission=commission,
            payment_service_fee=payment_service_fee,
            processing_fee=processing_fee,
            bank_destination=bank_destination,
            statement_id=statement_id,
            payments_api=payments_api,
        )


        transaction_details_booking_type_0.additional_properties = d
        return transaction_details_booking_type_0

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
