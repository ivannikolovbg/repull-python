from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.act_on_expedia_reservation_body_action import ActOnExpediaReservationBodyAction
from ..types import UNSET, Unset






T = TypeVar("T", bound="ActOnExpediaReservationBody")



@_attrs_define
class ActOnExpediaReservationBody:
    """ 
        Attributes:
            action (ActOnExpediaReservationBodyAction):
            name (str | Unset):
            reason (str | Unset):
            reason_code (str | Unset):
            confirmation_code (str | Unset):
            amount (float | Unset):
            payment_id (str | Unset):
            refund_level (str | Unset):
            preview (bool | Unset):
     """

    action: ActOnExpediaReservationBodyAction
    name: str | Unset = UNSET
    reason: str | Unset = UNSET
    reason_code: str | Unset = UNSET
    confirmation_code: str | Unset = UNSET
    amount: float | Unset = UNSET
    payment_id: str | Unset = UNSET
    refund_level: str | Unset = UNSET
    preview: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        name = self.name

        reason = self.reason

        reason_code = self.reason_code

        confirmation_code = self.confirmation_code

        amount = self.amount

        payment_id = self.payment_id

        refund_level = self.refund_level

        preview = self.preview


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if confirmation_code is not UNSET:
            field_dict["confirmation_code"] = confirmation_code
        if amount is not UNSET:
            field_dict["amount"] = amount
        if payment_id is not UNSET:
            field_dict["payment_id"] = payment_id
        if refund_level is not UNSET:
            field_dict["refund_level"] = refund_level
        if preview is not UNSET:
            field_dict["preview"] = preview

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = ActOnExpediaReservationBodyAction(d.pop("action"))




        name = d.pop("name", UNSET)

        reason = d.pop("reason", UNSET)

        reason_code = d.pop("reason_code", UNSET)

        confirmation_code = d.pop("confirmation_code", UNSET)

        amount = d.pop("amount", UNSET)

        payment_id = d.pop("payment_id", UNSET)

        refund_level = d.pop("refund_level", UNSET)

        preview = d.pop("preview", UNSET)

        act_on_expedia_reservation_body = cls(
            action=action,
            name=name,
            reason=reason,
            reason_code=reason_code,
            confirmation_code=confirmation_code,
            amount=amount,
            payment_id=payment_id,
            refund_level=refund_level,
            preview=preview,
        )


        act_on_expedia_reservation_body.additional_properties = d
        return act_on_expedia_reservation_body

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
