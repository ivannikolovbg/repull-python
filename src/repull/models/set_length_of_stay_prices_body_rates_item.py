from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.set_length_of_stay_prices_body_rates_item_check_in import SetLengthOfStayPricesBodyRatesItemCheckIn
  from ..models.set_length_of_stay_prices_body_rates_item_prices_item import SetLengthOfStayPricesBodyRatesItemPricesItem





T = TypeVar("T", bound="SetLengthOfStayPricesBodyRatesItem")



@_attrs_define
class SetLengthOfStayPricesBodyRatesItem:
    """ 
        Attributes:
            check_in (SetLengthOfStayPricesBodyRatesItemCheckIn):
            guests (int): The party size these prices are for.
            prices (list[SetLengthOfStayPricesBodyRatesItemPricesItem]):
     """

    check_in: SetLengthOfStayPricesBodyRatesItemCheckIn
    guests: int
    prices: list[SetLengthOfStayPricesBodyRatesItemPricesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_length_of_stay_prices_body_rates_item_check_in import SetLengthOfStayPricesBodyRatesItemCheckIn
        from ..models.set_length_of_stay_prices_body_rates_item_prices_item import SetLengthOfStayPricesBodyRatesItemPricesItem
        check_in = self.check_in.to_dict()

        guests = self.guests

        prices = []
        for prices_item_data in self.prices:
            prices_item = prices_item_data.to_dict()
            prices.append(prices_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "checkIn": check_in,
            "guests": guests,
            "prices": prices,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_length_of_stay_prices_body_rates_item_check_in import SetLengthOfStayPricesBodyRatesItemCheckIn
        from ..models.set_length_of_stay_prices_body_rates_item_prices_item import SetLengthOfStayPricesBodyRatesItemPricesItem
        d = dict(src_dict)
        check_in = SetLengthOfStayPricesBodyRatesItemCheckIn.from_dict(d.pop("checkIn"))




        guests = d.pop("guests")

        prices = []
        _prices = d.pop("prices")
        for prices_item_data in (_prices):
            prices_item = SetLengthOfStayPricesBodyRatesItemPricesItem.from_dict(prices_item_data)



            prices.append(prices_item)


        set_length_of_stay_prices_body_rates_item = cls(
            check_in=check_in,
            guests=guests,
            prices=prices,
        )


        set_length_of_stay_prices_body_rates_item.additional_properties = d
        return set_length_of_stay_prices_body_rates_item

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
