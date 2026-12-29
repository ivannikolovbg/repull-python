from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item import GetLengthOfStayPricesResponse200DataSendsItemRatesItem
  from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item import GetLengthOfStayPricesResponse200DataSendsItemResultsItem





T = TypeVar("T", bound="GetLengthOfStayPricesResponse200DataSendsItem")



@_attrs_define
class GetLengthOfStayPricesResponse200DataSendsItem:
    """ 
        Attributes:
            sent_at (datetime.datetime | Unset):
            currency (None | str | Unset):
            rate_plan_id (None | str | Unset):
            rates (list[GetLengthOfStayPricesResponse200DataSendsItemRatesItem] | Unset):
            results (list[GetLengthOfStayPricesResponse200DataSendsItemResultsItem] | Unset):
     """

    sent_at: datetime.datetime | Unset = UNSET
    currency: None | str | Unset = UNSET
    rate_plan_id: None | str | Unset = UNSET
    rates: list[GetLengthOfStayPricesResponse200DataSendsItemRatesItem] | Unset = UNSET
    results: list[GetLengthOfStayPricesResponse200DataSendsItemResultsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item import GetLengthOfStayPricesResponse200DataSendsItemRatesItem
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item import GetLengthOfStayPricesResponse200DataSendsItemResultsItem
        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        rate_plan_id: None | str | Unset
        if isinstance(self.rate_plan_id, Unset):
            rate_plan_id = UNSET
        else:
            rate_plan_id = self.rate_plan_id

        rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = []
            for rates_item_data in self.rates:
                rates_item = rates_item_data.to_dict()
                rates.append(rates_item)



        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if currency is not UNSET:
            field_dict["currency"] = currency
        if rate_plan_id is not UNSET:
            field_dict["ratePlanId"] = rate_plan_id
        if rates is not UNSET:
            field_dict["rates"] = rates
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_rates_item import GetLengthOfStayPricesResponse200DataSendsItemRatesItem
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item import GetLengthOfStayPricesResponse200DataSendsItemResultsItem
        d = dict(src_dict)
        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at,  Unset):
            sent_at = UNSET
        else:
            sent_at = isoparse(_sent_at)




        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_rate_plan_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_plan_id = _parse_rate_plan_id(d.pop("ratePlanId", UNSET))


        _rates = d.pop("rates", UNSET)
        rates: list[GetLengthOfStayPricesResponse200DataSendsItemRatesItem] | Unset = UNSET
        if _rates is not UNSET:
            rates = []
            for rates_item_data in _rates:
                rates_item = GetLengthOfStayPricesResponse200DataSendsItemRatesItem.from_dict(rates_item_data)



                rates.append(rates_item)


        _results = d.pop("results", UNSET)
        results: list[GetLengthOfStayPricesResponse200DataSendsItemResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = GetLengthOfStayPricesResponse200DataSendsItemResultsItem.from_dict(results_item_data)



                results.append(results_item)


        get_length_of_stay_prices_response_200_data_sends_item = cls(
            sent_at=sent_at,
            currency=currency,
            rate_plan_id=rate_plan_id,
            rates=rates,
            results=results,
        )


        get_length_of_stay_prices_response_200_data_sends_item.additional_properties = d
        return get_length_of_stay_prices_response_200_data_sends_item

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
