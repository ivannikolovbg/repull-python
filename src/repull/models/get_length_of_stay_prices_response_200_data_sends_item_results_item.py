from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item_applied import GetLengthOfStayPricesResponse200DataSendsItemResultsItemApplied
from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item_channel import GetLengthOfStayPricesResponse200DataSendsItemResultsItemChannel
from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item_status import GetLengthOfStayPricesResponse200DataSendsItemResultsItemStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item_error import GetLengthOfStayPricesResponse200DataSendsItemResultsItemError





T = TypeVar("T", bound="GetLengthOfStayPricesResponse200DataSendsItemResultsItem")



@_attrs_define
class GetLengthOfStayPricesResponse200DataSendsItemResultsItem:
    """ 
        Attributes:
            channel (GetLengthOfStayPricesResponse200DataSendsItemResultsItemChannel | Unset):
            status (GetLengthOfStayPricesResponse200DataSendsItemResultsItemStatus | Unset):
            applied (GetLengthOfStayPricesResponse200DataSendsItemResultsItemApplied | Unset):
            rate_plan_ids (list[str] | Unset):
            channel_listing_ids (list[str] | Unset): Airbnb: the listing written.
            records (int | Unset): Airbnb: records sent (one per check-in date and party size).
            error (GetLengthOfStayPricesResponse200DataSendsItemResultsItemError | Unset):
     """

    channel: GetLengthOfStayPricesResponse200DataSendsItemResultsItemChannel | Unset = UNSET
    status: GetLengthOfStayPricesResponse200DataSendsItemResultsItemStatus | Unset = UNSET
    applied: GetLengthOfStayPricesResponse200DataSendsItemResultsItemApplied | Unset = UNSET
    rate_plan_ids: list[str] | Unset = UNSET
    channel_listing_ids: list[str] | Unset = UNSET
    records: int | Unset = UNSET
    error: GetLengthOfStayPricesResponse200DataSendsItemResultsItemError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item_error import GetLengthOfStayPricesResponse200DataSendsItemResultsItemError
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        applied: str | Unset = UNSET
        if not isinstance(self.applied, Unset):
            applied = self.applied.value


        rate_plan_ids: list[str] | Unset = UNSET
        if not isinstance(self.rate_plan_ids, Unset):
            rate_plan_ids = self.rate_plan_ids



        channel_listing_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_listing_ids, Unset):
            channel_listing_ids = self.channel_listing_ids



        records = self.records

        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if status is not UNSET:
            field_dict["status"] = status
        if applied is not UNSET:
            field_dict["applied"] = applied
        if rate_plan_ids is not UNSET:
            field_dict["ratePlanIds"] = rate_plan_ids
        if channel_listing_ids is not UNSET:
            field_dict["channelListingIds"] = channel_listing_ids
        if records is not UNSET:
            field_dict["records"] = records
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_length_of_stay_prices_response_200_data_sends_item_results_item_error import GetLengthOfStayPricesResponse200DataSendsItemResultsItemError
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: GetLengthOfStayPricesResponse200DataSendsItemResultsItemChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = GetLengthOfStayPricesResponse200DataSendsItemResultsItemChannel(_channel)




        _status = d.pop("status", UNSET)
        status: GetLengthOfStayPricesResponse200DataSendsItemResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = GetLengthOfStayPricesResponse200DataSendsItemResultsItemStatus(_status)




        _applied = d.pop("applied", UNSET)
        applied: GetLengthOfStayPricesResponse200DataSendsItemResultsItemApplied | Unset
        if isinstance(_applied,  Unset):
            applied = UNSET
        else:
            applied = GetLengthOfStayPricesResponse200DataSendsItemResultsItemApplied(_applied)




        rate_plan_ids = cast(list[str], d.pop("ratePlanIds", UNSET))


        channel_listing_ids = cast(list[str], d.pop("channelListingIds", UNSET))


        records = d.pop("records", UNSET)

        _error = d.pop("error", UNSET)
        error: GetLengthOfStayPricesResponse200DataSendsItemResultsItemError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = GetLengthOfStayPricesResponse200DataSendsItemResultsItemError.from_dict(_error)




        get_length_of_stay_prices_response_200_data_sends_item_results_item = cls(
            channel=channel,
            status=status,
            applied=applied,
            rate_plan_ids=rate_plan_ids,
            channel_listing_ids=channel_listing_ids,
            records=records,
            error=error,
        )


        get_length_of_stay_prices_response_200_data_sends_item_results_item.additional_properties = d
        return get_length_of_stay_prices_response_200_data_sends_item_results_item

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
