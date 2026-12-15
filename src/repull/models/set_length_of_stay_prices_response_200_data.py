from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_length_of_stay_prices_response_200_data_applied import SetLengthOfStayPricesResponse200DataApplied
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_length_of_stay_prices_response_200_data_results_item import SetLengthOfStayPricesResponse200DataResultsItem





T = TypeVar("T", bound="SetLengthOfStayPricesResponse200Data")



@_attrs_define
class SetLengthOfStayPricesResponse200Data:
    """ 
        Attributes:
            listing_id (int | Unset):
            currency (str | Unset):
            applied (SetLengthOfStayPricesResponse200DataApplied | Unset):
            results (list[SetLengthOfStayPricesResponse200DataResultsItem] | Unset):
     """

    listing_id: int | Unset = UNSET
    currency: str | Unset = UNSET
    applied: SetLengthOfStayPricesResponse200DataApplied | Unset = UNSET
    results: list[SetLengthOfStayPricesResponse200DataResultsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_length_of_stay_prices_response_200_data_results_item import SetLengthOfStayPricesResponse200DataResultsItem
        listing_id = self.listing_id

        currency = self.currency

        applied: str | Unset = UNSET
        if not isinstance(self.applied, Unset):
            applied = self.applied.value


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
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if applied is not UNSET:
            field_dict["applied"] = applied
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_length_of_stay_prices_response_200_data_results_item import SetLengthOfStayPricesResponse200DataResultsItem
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        currency = d.pop("currency", UNSET)

        _applied = d.pop("applied", UNSET)
        applied: SetLengthOfStayPricesResponse200DataApplied | Unset
        if isinstance(_applied,  Unset):
            applied = UNSET
        else:
            applied = SetLengthOfStayPricesResponse200DataApplied(_applied)




        _results = d.pop("results", UNSET)
        results: list[SetLengthOfStayPricesResponse200DataResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = SetLengthOfStayPricesResponse200DataResultsItem.from_dict(results_item_data)



                results.append(results_item)


        set_length_of_stay_prices_response_200_data = cls(
            listing_id=listing_id,
            currency=currency,
            applied=applied,
            results=results,
        )


        set_length_of_stay_prices_response_200_data.additional_properties = d
        return set_length_of_stay_prices_response_200_data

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
