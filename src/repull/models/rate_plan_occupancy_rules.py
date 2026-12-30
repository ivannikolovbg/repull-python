from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_occupancy_rules_applied import RatePlanOccupancyRulesApplied
from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanOccupancyRules")



@_attrs_define
class RatePlanOccupancyRules:
    """ Expedia, only on the answer to a PATCH with `occupancyRules`: what the plan now holds.

        Attributes:
            leading_occupancy (int | Unset):
            additional_per_guest (float | Unset):
            applied (RatePlanOccupancyRulesApplied | Unset):
     """

    leading_occupancy: int | Unset = UNSET
    additional_per_guest: float | Unset = UNSET
    applied: RatePlanOccupancyRulesApplied | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        leading_occupancy = self.leading_occupancy

        additional_per_guest = self.additional_per_guest

        applied: str | Unset = UNSET
        if not isinstance(self.applied, Unset):
            applied = self.applied.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if leading_occupancy is not UNSET:
            field_dict["leadingOccupancy"] = leading_occupancy
        if additional_per_guest is not UNSET:
            field_dict["additionalPerGuest"] = additional_per_guest
        if applied is not UNSET:
            field_dict["applied"] = applied

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        leading_occupancy = d.pop("leadingOccupancy", UNSET)

        additional_per_guest = d.pop("additionalPerGuest", UNSET)

        _applied = d.pop("applied", UNSET)
        applied: RatePlanOccupancyRulesApplied | Unset
        if isinstance(_applied,  Unset):
            applied = UNSET
        else:
            applied = RatePlanOccupancyRulesApplied(_applied)




        rate_plan_occupancy_rules = cls(
            leading_occupancy=leading_occupancy,
            additional_per_guest=additional_per_guest,
            applied=applied,
        )


        rate_plan_occupancy_rules.additional_properties = d
        return rate_plan_occupancy_rules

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
