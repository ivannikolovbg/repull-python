from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_length_of_stay_prices_body_channels_item import SetLengthOfStayPricesBodyChannelsItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_length_of_stay_prices_body_rates_item import SetLengthOfStayPricesBodyRatesItem





T = TypeVar("T", bound="SetLengthOfStayPricesBody")



@_attrs_define
class SetLengthOfStayPricesBody:
    """ 
        Attributes:
            rates (list[SetLengthOfStayPricesBodyRatesItem]):
            channels (list[SetLengthOfStayPricesBodyChannelsItem] | Unset): Default: every connected Airbnb / Booking.com
                channel.
            rate_plan_id (str | Unset): Booking.com only: one rate plan, e.g. `booking:58016537`.
     """

    rates: list[SetLengthOfStayPricesBodyRatesItem]
    channels: list[SetLengthOfStayPricesBodyChannelsItem] | Unset = UNSET
    rate_plan_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_length_of_stay_prices_body_rates_item import SetLengthOfStayPricesBodyRatesItem
        rates = []
        for rates_item_data in self.rates:
            rates_item = rates_item_data.to_dict()
            rates.append(rates_item)



        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.value
                channels.append(channels_item)



        rate_plan_id = self.rate_plan_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "rates": rates,
        })
        if channels is not UNSET:
            field_dict["channels"] = channels
        if rate_plan_id is not UNSET:
            field_dict["ratePlanId"] = rate_plan_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_length_of_stay_prices_body_rates_item import SetLengthOfStayPricesBodyRatesItem
        d = dict(src_dict)
        rates = []
        _rates = d.pop("rates")
        for rates_item_data in (_rates):
            rates_item = SetLengthOfStayPricesBodyRatesItem.from_dict(rates_item_data)



            rates.append(rates_item)


        _channels = d.pop("channels", UNSET)
        channels: list[SetLengthOfStayPricesBodyChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = SetLengthOfStayPricesBodyChannelsItem(channels_item_data)



                channels.append(channels_item)


        rate_plan_id = d.pop("ratePlanId", UNSET)

        set_length_of_stay_prices_body = cls(
            rates=rates,
            channels=channels,
            rate_plan_id=rate_plan_id,
        )


        set_length_of_stay_prices_body.additional_properties = d
        return set_length_of_stay_prices_body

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
