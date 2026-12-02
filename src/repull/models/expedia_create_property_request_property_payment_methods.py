from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_create_property_request_property_payment_methods_cards_item import ExpediaCreatePropertyRequestPropertyPaymentMethodsCardsItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ExpediaCreatePropertyRequestPropertyPaymentMethods")



@_attrs_define
class ExpediaCreatePropertyRequestPropertyPaymentMethods:
    """ Cards the property accepts at the property (for stays it collects itself).

        Attributes:
            cards (list[ExpediaCreatePropertyRequestPropertyPaymentMethodsCardsItem] | Unset):
            cash (bool | Unset):
     """

    cards: list[ExpediaCreatePropertyRequestPropertyPaymentMethodsCardsItem] | Unset = UNSET
    cash: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cards: list[str] | Unset = UNSET
        if not isinstance(self.cards, Unset):
            cards = []
            for cards_item_data in self.cards:
                cards_item = cards_item_data.value
                cards.append(cards_item)



        cash = self.cash


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cards is not UNSET:
            field_dict["cards"] = cards
        if cash is not UNSET:
            field_dict["cash"] = cash

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _cards = d.pop("cards", UNSET)
        cards: list[ExpediaCreatePropertyRequestPropertyPaymentMethodsCardsItem] | Unset = UNSET
        if _cards is not UNSET:
            cards = []
            for cards_item_data in _cards:
                cards_item = ExpediaCreatePropertyRequestPropertyPaymentMethodsCardsItem(cards_item_data)



                cards.append(cards_item)


        cash = d.pop("cash", UNSET)

        expedia_create_property_request_property_payment_methods = cls(
            cards=cards,
            cash=cash,
        )


        expedia_create_property_request_property_payment_methods.additional_properties = d
        return expedia_create_property_request_property_payment_methods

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
