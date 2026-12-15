from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_length_of_stay_discounts_response_200_data_channels_item import SetLengthOfStayDiscountsResponse200DataChannelsItem
  from ..models.set_length_of_stay_discounts_response_200_data_discounts_item import SetLengthOfStayDiscountsResponse200DataDiscountsItem
  from ..models.set_length_of_stay_discounts_response_200_data_results_item import SetLengthOfStayDiscountsResponse200DataResultsItem





T = TypeVar("T", bound="SetLengthOfStayDiscountsResponse200Data")



@_attrs_define
class SetLengthOfStayDiscountsResponse200Data:
    """ 
        Attributes:
            listing_id (int | Unset):  Example: 30084.
            discounts (list[SetLengthOfStayDiscountsResponse200DataDiscountsItem] | Unset):
            managed (bool | Unset): False while the listing never set tiers: its weekly and monthly discounts are shown as
                the 7- and 28-night tiers.
            channels (list[SetLengthOfStayDiscountsResponse200DataChannelsItem] | Unset):
            results (list[SetLengthOfStayDiscountsResponse200DataResultsItem] | Unset):
     """

    listing_id: int | Unset = UNSET
    discounts: list[SetLengthOfStayDiscountsResponse200DataDiscountsItem] | Unset = UNSET
    managed: bool | Unset = UNSET
    channels: list[SetLengthOfStayDiscountsResponse200DataChannelsItem] | Unset = UNSET
    results: list[SetLengthOfStayDiscountsResponse200DataResultsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_length_of_stay_discounts_response_200_data_channels_item import SetLengthOfStayDiscountsResponse200DataChannelsItem
        from ..models.set_length_of_stay_discounts_response_200_data_discounts_item import SetLengthOfStayDiscountsResponse200DataDiscountsItem
        from ..models.set_length_of_stay_discounts_response_200_data_results_item import SetLengthOfStayDiscountsResponse200DataResultsItem
        listing_id = self.listing_id

        discounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.discounts, Unset):
            discounts = []
            for discounts_item_data in self.discounts:
                discounts_item = discounts_item_data.to_dict()
                discounts.append(discounts_item)



        managed = self.managed

        channels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item = channels_item_data.to_dict()
                channels.append(channels_item)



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
        if discounts is not UNSET:
            field_dict["discounts"] = discounts
        if managed is not UNSET:
            field_dict["managed"] = managed
        if channels is not UNSET:
            field_dict["channels"] = channels
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_length_of_stay_discounts_response_200_data_channels_item import SetLengthOfStayDiscountsResponse200DataChannelsItem
        from ..models.set_length_of_stay_discounts_response_200_data_discounts_item import SetLengthOfStayDiscountsResponse200DataDiscountsItem
        from ..models.set_length_of_stay_discounts_response_200_data_results_item import SetLengthOfStayDiscountsResponse200DataResultsItem
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        _discounts = d.pop("discounts", UNSET)
        discounts: list[SetLengthOfStayDiscountsResponse200DataDiscountsItem] | Unset = UNSET
        if _discounts is not UNSET:
            discounts = []
            for discounts_item_data in _discounts:
                discounts_item = SetLengthOfStayDiscountsResponse200DataDiscountsItem.from_dict(discounts_item_data)



                discounts.append(discounts_item)


        managed = d.pop("managed", UNSET)

        _channels = d.pop("channels", UNSET)
        channels: list[SetLengthOfStayDiscountsResponse200DataChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = SetLengthOfStayDiscountsResponse200DataChannelsItem.from_dict(channels_item_data)



                channels.append(channels_item)


        _results = d.pop("results", UNSET)
        results: list[SetLengthOfStayDiscountsResponse200DataResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = SetLengthOfStayDiscountsResponse200DataResultsItem.from_dict(results_item_data)



                results.append(results_item)


        set_length_of_stay_discounts_response_200_data = cls(
            listing_id=listing_id,
            discounts=discounts,
            managed=managed,
            channels=channels,
            results=results,
        )


        set_length_of_stay_discounts_response_200_data.additional_properties = d
        return set_length_of_stay_discounts_response_200_data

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
