from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="SetUsageSpendCapBody")



@_attrs_define
class SetUsageSpendCapBody:
    """ 
        Attributes:
            monthly_cap_usd (float | None): The cap in USD (rounded to cents). `null` removes the cap. Example: 50.
     """

    monthly_cap_usd: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        monthly_cap_usd: float | None
        monthly_cap_usd = self.monthly_cap_usd


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "monthlyCapUsd": monthly_cap_usd,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_monthly_cap_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        monthly_cap_usd = _parse_monthly_cap_usd(d.pop("monthlyCapUsd"))


        set_usage_spend_cap_body = cls(
            monthly_cap_usd=monthly_cap_usd,
        )


        set_usage_spend_cap_body.additional_properties = d
        return set_usage_spend_cap_body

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
