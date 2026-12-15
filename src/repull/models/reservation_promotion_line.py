from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_promotion_line_promotion_type import ReservationPromotionLinePromotionType
from ..types import UNSET, Unset






T = TypeVar("T", bound="ReservationPromotionLine")



@_attrs_define
class ReservationPromotionLine:
    """ One channel promotion applied to the stay (Airbnb). `promotionId` is the promotion’s `externalId` in `GET
    /v1/listings/{id}/promotions`, so a booking can be traced to the exact promotion.

        Attributes:
            amount (float): Discount it gave, a positive amount in the reservation `currency`. Example: 45.6.
            promotion_id (str | Unset): The channel’s promotion id. Omitted when the channel did not send one. Example:
                1725584553616326207.
            type_ (str | Unset): The channel’s promotion type, verbatim. Example: HIGH_RATED_GUEST_DISCOUNT.
            promotion_type (ReservationPromotionLinePromotionType | Unset): The promotion type as `GET
                /v1/listings/{id}/promotions` names it.
     """

    amount: float
    promotion_id: str | Unset = UNSET
    type_: str | Unset = UNSET
    promotion_type: ReservationPromotionLinePromotionType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        promotion_id = self.promotion_id

        type_ = self.type_

        promotion_type: str | Unset = UNSET
        if not isinstance(self.promotion_type, Unset):
            promotion_type = self.promotion_type.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "amount": amount,
        })
        if promotion_id is not UNSET:
            field_dict["promotionId"] = promotion_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if promotion_type is not UNSET:
            field_dict["promotionType"] = promotion_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        promotion_id = d.pop("promotionId", UNSET)

        type_ = d.pop("type", UNSET)

        _promotion_type = d.pop("promotionType", UNSET)
        promotion_type: ReservationPromotionLinePromotionType | Unset
        if isinstance(_promotion_type,  Unset):
            promotion_type = UNSET
        else:
            promotion_type = ReservationPromotionLinePromotionType(_promotion_type)




        reservation_promotion_line = cls(
            amount=amount,
            promotion_id=promotion_id,
            type_=type_,
            promotion_type=promotion_type,
        )


        reservation_promotion_line.additional_properties = d
        return reservation_promotion_line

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
