from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetUsageTierResponse200BillableType0SplitType0")



@_attrs_define
class GetUsageTierResponse200BillableType0SplitType0:
    """ Only when the plan bills channel-connected and PMS-only listings separately; otherwise `null`. Counts in `unit`. The
    included listings are free whichever kind they are.

        Attributes:
            included_listings (int | Unset): Count (in `unit`) the plan includes at no extra charge. Example: 10.
            ota_billed (int | Unset): Channel-connected count billed after the included ones. Example: 38.
            pms_billed (int | Unset): PMS-only count billed after the included ones. Example: 14.
     """

    included_listings: int | Unset = UNSET
    ota_billed: int | Unset = UNSET
    pms_billed: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        included_listings = self.included_listings

        ota_billed = self.ota_billed

        pms_billed = self.pms_billed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if included_listings is not UNSET:
            field_dict["includedListings"] = included_listings
        if ota_billed is not UNSET:
            field_dict["otaBilled"] = ota_billed
        if pms_billed is not UNSET:
            field_dict["pmsBilled"] = pms_billed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        included_listings = d.pop("includedListings", UNSET)

        ota_billed = d.pop("otaBilled", UNSET)

        pms_billed = d.pop("pmsBilled", UNSET)

        get_usage_tier_response_200_billable_type_0_split_type_0 = cls(
            included_listings=included_listings,
            ota_billed=ota_billed,
            pms_billed=pms_billed,
        )


        get_usage_tier_response_200_billable_type_0_split_type_0.additional_properties = d
        return get_usage_tier_response_200_billable_type_0_split_type_0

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
