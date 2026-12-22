from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transaction_details_expedia_type_0_kind import TransactionDetailsExpediaType0Kind
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TransactionDetailsExpediaType0")



@_attrs_define
class TransactionDetailsExpediaType0:
    """ 
        Attributes:
            property_id (str | Unset):
            kind (TransactionDetailsExpediaType0Kind | Unset): `payment`: Expedia paid the property. `invoice`: the property
                owes Expedia (stays it collected itself).
            payment_method (None | str | Unset):
            balance_due (float | None | Unset): On an invoice: what is still owed.
     """

    property_id: str | Unset = UNSET
    kind: TransactionDetailsExpediaType0Kind | Unset = UNSET
    payment_method: None | str | Unset = UNSET
    balance_due: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        property_id = self.property_id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value


        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        balance_due: float | None | Unset
        if isinstance(self.balance_due, Unset):
            balance_due = UNSET
        else:
            balance_due = self.balance_due


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if balance_due is not UNSET:
            field_dict["balanceDue"] = balance_due

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: TransactionDetailsExpediaType0Kind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = TransactionDetailsExpediaType0Kind(_kind)




        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_balance_due(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        balance_due = _parse_balance_due(d.pop("balanceDue", UNSET))


        transaction_details_expedia_type_0 = cls(
            property_id=property_id,
            kind=kind,
            payment_method=payment_method,
            balance_due=balance_due,
        )


        transaction_details_expedia_type_0.additional_properties = d
        return transaction_details_expedia_type_0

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
