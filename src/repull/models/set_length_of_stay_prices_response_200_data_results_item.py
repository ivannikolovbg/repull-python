from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_length_of_stay_prices_response_200_data_results_item_applied import SetLengthOfStayPricesResponse200DataResultsItemApplied
from ..models.set_length_of_stay_prices_response_200_data_results_item_channel import SetLengthOfStayPricesResponse200DataResultsItemChannel
from ..models.set_length_of_stay_prices_response_200_data_results_item_status import SetLengthOfStayPricesResponse200DataResultsItemStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_length_of_stay_prices_response_200_data_results_item_error import SetLengthOfStayPricesResponse200DataResultsItemError





T = TypeVar("T", bound="SetLengthOfStayPricesResponse200DataResultsItem")



@_attrs_define
class SetLengthOfStayPricesResponse200DataResultsItem:
    """ 
        Attributes:
            channel (SetLengthOfStayPricesResponse200DataResultsItemChannel | Unset):
            status (SetLengthOfStayPricesResponse200DataResultsItemStatus | Unset):
            applied (SetLengthOfStayPricesResponse200DataResultsItemApplied | Unset):
            rate_plan_ids (list[str] | Unset):
            records (int | Unset): Airbnb: records sent (one per check-in date and party size).
            error (SetLengthOfStayPricesResponse200DataResultsItemError | Unset):
     """

    channel: SetLengthOfStayPricesResponse200DataResultsItemChannel | Unset = UNSET
    status: SetLengthOfStayPricesResponse200DataResultsItemStatus | Unset = UNSET
    applied: SetLengthOfStayPricesResponse200DataResultsItemApplied | Unset = UNSET
    rate_plan_ids: list[str] | Unset = UNSET
    records: int | Unset = UNSET
    error: SetLengthOfStayPricesResponse200DataResultsItemError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_length_of_stay_prices_response_200_data_results_item_error import SetLengthOfStayPricesResponse200DataResultsItemError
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
        if records is not UNSET:
            field_dict["records"] = records
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_length_of_stay_prices_response_200_data_results_item_error import SetLengthOfStayPricesResponse200DataResultsItemError
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: SetLengthOfStayPricesResponse200DataResultsItemChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = SetLengthOfStayPricesResponse200DataResultsItemChannel(_channel)




        _status = d.pop("status", UNSET)
        status: SetLengthOfStayPricesResponse200DataResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = SetLengthOfStayPricesResponse200DataResultsItemStatus(_status)




        _applied = d.pop("applied", UNSET)
        applied: SetLengthOfStayPricesResponse200DataResultsItemApplied | Unset
        if isinstance(_applied,  Unset):
            applied = UNSET
        else:
            applied = SetLengthOfStayPricesResponse200DataResultsItemApplied(_applied)




        rate_plan_ids = cast(list[str], d.pop("ratePlanIds", UNSET))


        records = d.pop("records", UNSET)

        _error = d.pop("error", UNSET)
        error: SetLengthOfStayPricesResponse200DataResultsItemError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = SetLengthOfStayPricesResponse200DataResultsItemError.from_dict(_error)




        set_length_of_stay_prices_response_200_data_results_item = cls(
            channel=channel,
            status=status,
            applied=applied,
            rate_plan_ids=rate_plan_ids,
            records=records,
            error=error,
        )


        set_length_of_stay_prices_response_200_data_results_item.additional_properties = d
        return set_length_of_stay_prices_response_200_data_results_item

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
