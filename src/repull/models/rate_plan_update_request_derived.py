from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_update_request_derived_kind import RatePlanUpdateRequestDerivedKind
from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanUpdateRequestDerived")



@_attrs_define
class RatePlanUpdateRequestDerived:
    """ Expedia: `{ adjustPercent }` on a derived plan, sent on its own (with `confirm` at most). Its parent and kind can't
    change.

        Attributes:
            parent_rate_plan_id (str | Unset):
            adjust_percent (float | Unset):
            kind (RatePlanUpdateRequestDerivedKind | Unset):
            follows_restrictions (bool | Unset):
            follows_closed (bool | Unset):
            follows_cancellation_policy (bool | Unset):
     """

    parent_rate_plan_id: str | Unset = UNSET
    adjust_percent: float | Unset = UNSET
    kind: RatePlanUpdateRequestDerivedKind | Unset = UNSET
    follows_restrictions: bool | Unset = UNSET
    follows_closed: bool | Unset = UNSET
    follows_cancellation_policy: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        parent_rate_plan_id = self.parent_rate_plan_id

        adjust_percent = self.adjust_percent

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value


        follows_restrictions = self.follows_restrictions

        follows_closed = self.follows_closed

        follows_cancellation_policy = self.follows_cancellation_policy


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if parent_rate_plan_id is not UNSET:
            field_dict["parentRatePlanId"] = parent_rate_plan_id
        if adjust_percent is not UNSET:
            field_dict["adjustPercent"] = adjust_percent
        if kind is not UNSET:
            field_dict["kind"] = kind
        if follows_restrictions is not UNSET:
            field_dict["followsRestrictions"] = follows_restrictions
        if follows_closed is not UNSET:
            field_dict["followsClosed"] = follows_closed
        if follows_cancellation_policy is not UNSET:
            field_dict["followsCancellationPolicy"] = follows_cancellation_policy

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        parent_rate_plan_id = d.pop("parentRatePlanId", UNSET)

        adjust_percent = d.pop("adjustPercent", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: RatePlanUpdateRequestDerivedKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = RatePlanUpdateRequestDerivedKind(_kind)




        follows_restrictions = d.pop("followsRestrictions", UNSET)

        follows_closed = d.pop("followsClosed", UNSET)

        follows_cancellation_policy = d.pop("followsCancellationPolicy", UNSET)

        rate_plan_update_request_derived = cls(
            parent_rate_plan_id=parent_rate_plan_id,
            adjust_percent=adjust_percent,
            kind=kind,
            follows_restrictions=follows_restrictions,
            follows_closed=follows_closed,
            follows_cancellation_policy=follows_cancellation_policy,
        )


        rate_plan_update_request_derived.additional_properties = d
        return rate_plan_update_request_derived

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
