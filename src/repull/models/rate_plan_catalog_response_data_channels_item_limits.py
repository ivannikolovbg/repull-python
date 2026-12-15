from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanCatalogResponseDataChannelsItemLimits")



@_attrs_define
class RatePlanCatalogResponseDataChannelsItemLimits:
    """ 
        Attributes:
            active_rate_plans (int | Unset):
            active_rate_plans_used (int | Unset):
            cancellation_policies (int | Unset):
            cancellation_policies_used (int | Unset):
     """

    active_rate_plans: int | Unset = UNSET
    active_rate_plans_used: int | Unset = UNSET
    cancellation_policies: int | Unset = UNSET
    cancellation_policies_used: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        active_rate_plans = self.active_rate_plans

        active_rate_plans_used = self.active_rate_plans_used

        cancellation_policies = self.cancellation_policies

        cancellation_policies_used = self.cancellation_policies_used


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if active_rate_plans is not UNSET:
            field_dict["activeRatePlans"] = active_rate_plans
        if active_rate_plans_used is not UNSET:
            field_dict["activeRatePlansUsed"] = active_rate_plans_used
        if cancellation_policies is not UNSET:
            field_dict["cancellationPolicies"] = cancellation_policies
        if cancellation_policies_used is not UNSET:
            field_dict["cancellationPoliciesUsed"] = cancellation_policies_used

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active_rate_plans = d.pop("activeRatePlans", UNSET)

        active_rate_plans_used = d.pop("activeRatePlansUsed", UNSET)

        cancellation_policies = d.pop("cancellationPolicies", UNSET)

        cancellation_policies_used = d.pop("cancellationPoliciesUsed", UNSET)

        rate_plan_catalog_response_data_channels_item_limits = cls(
            active_rate_plans=active_rate_plans,
            active_rate_plans_used=active_rate_plans_used,
            cancellation_policies=cancellation_policies,
            cancellation_policies_used=cancellation_policies_used,
        )


        rate_plan_catalog_response_data_channels_item_limits.additional_properties = d
        return rate_plan_catalog_response_data_channels_item_limits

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
