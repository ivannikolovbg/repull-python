from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item_check_in import GetLengthOfStayPricesResponse200DataSendsItemRatesItemCheckIn
  from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item_prices_item import GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem





T = TypeVar("T", bound="GetLengthOfStayPricesResponse200DataSendsItemRatesItem")



@_attrs_define
class GetLengthOfStayPricesResponse200DataSendsItemRatesItem:
    """ 
        Attributes:
            check_in (GetLengthOfStayPricesResponse200DataSendsItemRatesItemCheckIn | Unset):
            guests (int | Unset):
            prices (list[GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem] | Unset):
     """

    check_in: GetLengthOfStayPricesResponse200DataSendsItemRatesItemCheckIn | Unset = UNSET
    guests: int | Unset = UNSET
    prices: list[GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item_check_in import GetLengthOfStayPricesResponse200DataSendsItemRatesItemCheckIn
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item_prices_item import GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem
        check_in: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in, Unset):
            check_in = self.check_in.to_dict()

        guests = self.guests

        prices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.prices, Unset):
            prices = []
            for prices_item_data in self.prices:
                prices_item = prices_item_data.to_dict()
                prices.append(prices_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if check_in is not UNSET:
            field_dict["checkIn"] = check_in
        if guests is not UNSET:
            field_dict["guests"] = guests
        if prices is not UNSET:
            field_dict["prices"] = prices

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item_check_in import GetLengthOfStayPricesResponse200DataSendsItemRatesItemCheckIn
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item_prices_item import GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem
        d = dict(src_dict)
        _check_in = d.pop("checkIn", UNSET)
        check_in: GetLengthOfStayPricesResponse200DataSendsItemRatesItemCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = GetLengthOfStayPricesResponse200DataSendsItemRatesItemCheckIn.from_dict(_check_in)




        guests = d.pop("guests", UNSET)

        _prices = d.pop("prices", UNSET)
        prices: list[GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem] | Unset = UNSET
        if _prices is not UNSET:
            prices = []
            for prices_item_data in _prices:
                prices_item = GetLengthOfStayPricesResponse200DataSendsItemRatesItemPricesItem.from_dict(prices_item_data)



                prices.append(prices_item)


        get_length_of_stay_prices_response_200_data_sends_item_rates_item = cls(
            check_in=check_in,
            guests=guests,
            prices=prices,
        )


        get_length_of_stay_prices_response_200_data_sends_item_rates_item.additional_properties = d
        return get_length_of_stay_prices_response_200_data_sends_item_rates_item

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
