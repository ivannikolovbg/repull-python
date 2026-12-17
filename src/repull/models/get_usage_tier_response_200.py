from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_usage_tier_response_200_billing_unit import GetUsageTierResponse200BillingUnit
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_usage_tier_response_200_billable_type_0 import GetUsageTierResponse200BillableType0
  from ..models.get_usage_tier_response_200_limits import GetUsageTierResponse200Limits
  from ..models.get_usage_tier_response_200_remaining import GetUsageTierResponse200Remaining
  from ..models.get_usage_tier_response_200_used import GetUsageTierResponse200Used





T = TypeVar("T", bound="GetUsageTierResponse200")



@_attrs_define
class GetUsageTierResponse200:
    """ 
        Attributes:
            tier (str | Unset):
            limits (GetUsageTierResponse200Limits | Unset):
            used (GetUsageTierResponse200Used | Unset):
            remaining (GetUsageTierResponse200Remaining | Unset):
            daily_resets_at (datetime.datetime | Unset):
            resets_at (datetime.datetime | Unset):
            billing_unit (GetUsageTierResponse200BillingUnit | Unset): What the plan counts: `listing` (each billable
                listing counts 1, the default) or `room` (for hotels that list room types as listings: each billable listing
                counts its rooms, at least 1). A sub-workspace follows the plan of the workspace that opened it. `null` if it
                could not be read.
            billable (GetUsageTierResponse200BillableType0 | None | Unset): What the plan counts today. Billable listings
                are the active ones (not merged, not hotel shells) across the workspace and its sub-workspaces. `null` if it
                could not be read.
     """

    tier: str | Unset = UNSET
    limits: GetUsageTierResponse200Limits | Unset = UNSET
    used: GetUsageTierResponse200Used | Unset = UNSET
    remaining: GetUsageTierResponse200Remaining | Unset = UNSET
    daily_resets_at: datetime.datetime | Unset = UNSET
    resets_at: datetime.datetime | Unset = UNSET
    billing_unit: GetUsageTierResponse200BillingUnit | Unset = UNSET
    billable: GetUsageTierResponse200BillableType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_usage_tier_response_200_billable_type_0 import GetUsageTierResponse200BillableType0
        from ..models.get_usage_tier_response_200_limits import GetUsageTierResponse200Limits
        from ..models.get_usage_tier_response_200_remaining import GetUsageTierResponse200Remaining
        from ..models.get_usage_tier_response_200_used import GetUsageTierResponse200Used
        tier = self.tier

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        used: dict[str, Any] | Unset = UNSET
        if not isinstance(self.used, Unset):
            used = self.used.to_dict()

        remaining: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remaining, Unset):
            remaining = self.remaining.to_dict()

        daily_resets_at: str | Unset = UNSET
        if not isinstance(self.daily_resets_at, Unset):
            daily_resets_at = self.daily_resets_at.isoformat()

        resets_at: str | Unset = UNSET
        if not isinstance(self.resets_at, Unset):
            resets_at = self.resets_at.isoformat()

        billing_unit: str | Unset = UNSET
        if not isinstance(self.billing_unit, Unset):
            billing_unit = self.billing_unit.value


        billable: dict[str, Any] | None | Unset
        if isinstance(self.billable, Unset):
            billable = UNSET
        elif isinstance(self.billable, GetUsageTierResponse200BillableType0):
            billable = self.billable.to_dict()
        else:
            billable = self.billable


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if tier is not UNSET:
            field_dict["tier"] = tier
        if limits is not UNSET:
            field_dict["limits"] = limits
        if used is not UNSET:
            field_dict["used"] = used
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if daily_resets_at is not UNSET:
            field_dict["dailyResetsAt"] = daily_resets_at
        if resets_at is not UNSET:
            field_dict["resetsAt"] = resets_at
        if billing_unit is not UNSET:
            field_dict["billingUnit"] = billing_unit
        if billable is not UNSET:
            field_dict["billable"] = billable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_usage_tier_response_200_billable_type_0 import GetUsageTierResponse200BillableType0
        from ..models.get_usage_tier_response_200_limits import GetUsageTierResponse200Limits
        from ..models.get_usage_tier_response_200_remaining import GetUsageTierResponse200Remaining
        from ..models.get_usage_tier_response_200_used import GetUsageTierResponse200Used
        d = dict(src_dict)
        tier = d.pop("tier", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: GetUsageTierResponse200Limits | Unset
        if isinstance(_limits,  Unset):
            limits = UNSET
        else:
            limits = GetUsageTierResponse200Limits.from_dict(_limits)




        _used = d.pop("used", UNSET)
        used: GetUsageTierResponse200Used | Unset
        if isinstance(_used,  Unset):
            used = UNSET
        else:
            used = GetUsageTierResponse200Used.from_dict(_used)




        _remaining = d.pop("remaining", UNSET)
        remaining: GetUsageTierResponse200Remaining | Unset
        if isinstance(_remaining,  Unset):
            remaining = UNSET
        else:
            remaining = GetUsageTierResponse200Remaining.from_dict(_remaining)




        _daily_resets_at = d.pop("dailyResetsAt", UNSET)
        daily_resets_at: datetime.datetime | Unset
        if isinstance(_daily_resets_at,  Unset):
            daily_resets_at = UNSET
        else:
            daily_resets_at = isoparse(_daily_resets_at)




        _resets_at = d.pop("resetsAt", UNSET)
        resets_at: datetime.datetime | Unset
        if isinstance(_resets_at,  Unset):
            resets_at = UNSET
        else:
            resets_at = isoparse(_resets_at)




        _billing_unit = d.pop("billingUnit", UNSET)
        billing_unit: GetUsageTierResponse200BillingUnit | Unset
        if isinstance(_billing_unit,  Unset):
            billing_unit = UNSET
        else:
            billing_unit = GetUsageTierResponse200BillingUnit(_billing_unit)




        def _parse_billable(data: object) -> GetUsageTierResponse200BillableType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                billable_type_0 = GetUsageTierResponse200BillableType0.from_dict(data)



                return billable_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetUsageTierResponse200BillableType0 | None | Unset, data)

        billable = _parse_billable(d.pop("billable", UNSET))


        get_usage_tier_response_200 = cls(
            tier=tier,
            limits=limits,
            used=used,
            remaining=remaining,
            daily_resets_at=daily_resets_at,
            resets_at=resets_at,
            billing_unit=billing_unit,
            billable=billable,
        )


        get_usage_tier_response_200.additional_properties = d
        return get_usage_tier_response_200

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
