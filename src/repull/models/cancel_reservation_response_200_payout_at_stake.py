from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cancel_reservation_response_200_payout_at_stake_source_type_1 import CancelReservationResponse200PayoutAtStakeSourceType1
from ..models.cancel_reservation_response_200_payout_at_stake_source_type_2_type_1 import CancelReservationResponse200PayoutAtStakeSourceType2Type1
from ..models.cancel_reservation_response_200_payout_at_stake_source_type_3_type_1 import CancelReservationResponse200PayoutAtStakeSourceType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CancelReservationResponse200PayoutAtStake")



@_attrs_define
class CancelReservationResponse200PayoutAtStake:
    """ Dry run: what this booking pays you now. Airbnb: from Airbnb's current pricing snapshot (the highest version — never
    a pending alteration's).

        Attributes:
            amount (float | None | Unset):  Example: 1834.5.
            currency (None | str | Unset):  Example: USD.
            source (CancelReservationResponse200PayoutAtStakeSourceType1 |
                CancelReservationResponse200PayoutAtStakeSourceType2Type1 |
                CancelReservationResponse200PayoutAtStakeSourceType3Type1 | None | Unset):
     """

    amount: float | None | Unset = UNSET
    currency: None | str | Unset = UNSET
    source: CancelReservationResponse200PayoutAtStakeSourceType1 | CancelReservationResponse200PayoutAtStakeSourceType2Type1 | CancelReservationResponse200PayoutAtStakeSourceType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, CancelReservationResponse200PayoutAtStakeSourceType1):
            source = self.source.value
        elif isinstance(self.source, CancelReservationResponse200PayoutAtStakeSourceType2Type1):
            source = self.source.value
        elif isinstance(self.source, CancelReservationResponse200PayoutAtStakeSourceType3Type1):
            source = self.source.value
        else:
            source = self.source


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_source(data: object) -> CancelReservationResponse200PayoutAtStakeSourceType1 | CancelReservationResponse200PayoutAtStakeSourceType2Type1 | CancelReservationResponse200PayoutAtStakeSourceType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_1 = CancelReservationResponse200PayoutAtStakeSourceType1(data)



                return source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_2_type_1 = CancelReservationResponse200PayoutAtStakeSourceType2Type1(data)



                return source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_3_type_1 = CancelReservationResponse200PayoutAtStakeSourceType3Type1(data)



                return source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CancelReservationResponse200PayoutAtStakeSourceType1 | CancelReservationResponse200PayoutAtStakeSourceType2Type1 | CancelReservationResponse200PayoutAtStakeSourceType3Type1 | None | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        cancel_reservation_response_200_payout_at_stake = cls(
            amount=amount,
            currency=currency,
            source=source,
        )


        cancel_reservation_response_200_payout_at_stake.additional_properties = d
        return cancel_reservation_response_200_payout_at_stake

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
