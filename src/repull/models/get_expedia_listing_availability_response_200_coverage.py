from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetExpediaListingAvailabilityResponse200Coverage")



@_attrs_define
class GetExpediaListingAvailabilityResponse200Coverage:
    """ 
        Attributes:
            missing_dates (list[str] | Unset):
     """

    missing_dates: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        missing_dates: list[str] | Unset = UNSET
        if not isinstance(self.missing_dates, Unset):
            missing_dates = self.missing_dates




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if missing_dates is not UNSET:
            field_dict["missingDates"] = missing_dates

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        missing_dates = cast(list[str], d.pop("missingDates", UNSET))


        get_expedia_listing_availability_response_200_coverage = cls(
            missing_dates=missing_dates,
        )


        get_expedia_listing_availability_response_200_coverage.additional_properties = d
        return get_expedia_listing_availability_response_200_coverage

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
