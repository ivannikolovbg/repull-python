from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanListResponseCapabilitiesExpedia")



@_attrs_define
class RatePlanListResponseCapabilitiesExpedia:
    """ 
        Attributes:
            derived (bool | Unset):
            derived_reason (str | Unset):
     """

    derived: bool | Unset = UNSET
    derived_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        derived = self.derived

        derived_reason = self.derived_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if derived is not UNSET:
            field_dict["derived"] = derived
        if derived_reason is not UNSET:
            field_dict["derivedReason"] = derived_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        derived = d.pop("derived", UNSET)

        derived_reason = d.pop("derivedReason", UNSET)

        rate_plan_list_response_capabilities_expedia = cls(
            derived=derived,
            derived_reason=derived_reason,
        )


        rate_plan_list_response_capabilities_expedia.additional_properties = d
        return rate_plan_list_response_capabilities_expedia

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
