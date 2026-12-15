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






T = TypeVar("T", bound="SetLengthOfStayPricesBodyRatesItemCheckIn")



@_attrs_define
class SetLengthOfStayPricesBodyRatesItemCheckIn:
    """ 
        Attributes:
            start (datetime.date):
            end (datetime.date | Unset): Inclusive; at most 366 check-in dates. Defaults to `start`.
     """

    start: datetime.date
    end: datetime.date | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start = self.start.isoformat()

        end: str | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "start": start,
        })
        if end is not UNSET:
            field_dict["end"] = end

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start = isoparse(d.pop("start")).date()




        _end = d.pop("end", UNSET)
        end: datetime.date | Unset
        if isinstance(_end,  Unset):
            end = UNSET
        else:
            end = isoparse(_end).date()




        set_length_of_stay_prices_body_rates_item_check_in = cls(
            start=start,
            end=end,
        )


        set_length_of_stay_prices_body_rates_item_check_in.additional_properties = d
        return set_length_of_stay_prices_body_rates_item_check_in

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
