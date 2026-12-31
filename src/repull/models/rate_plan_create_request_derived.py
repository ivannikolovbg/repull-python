from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_create_request_derived_kind import RatePlanCreateRequestDerivedKind
from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanCreateRequestDerived")



@_attrs_define
class RatePlanCreateRequestDerived:
    """ 
        Attributes:
            parent_rate_plan_id (str): An active standalone plan of the same property (Booking.com) or of the listing's room
                type (Expedia, `expedia:<id>`). Example: booking:69393571.
            adjust_percent (float): Price change against the parent in percent, not 0. Expedia: a discount only (below 0),
                within the limits Partner Central sets for the property. Example: -10.
            kind (RatePlanCreateRequestDerivedKind | Unset): Expedia, required there: `non_refundable` (sold to every
                traveler, non-refundable) or `package` (sold only in Expedia packages, under the parent's policy).
                `cancellationPolicy: "non_refundable"` alone means `non_refundable`.
            follows_restrictions (bool | Unset): Expedia: always true. Default: True.
            follows_closed (bool | Unset): Expedia: always true. Default: True.
            follows_cancellation_policy (bool | Unset): Default: true without `cancellationPolicy`, false with one. Expedia:
                false for `non_refundable`, true for `package`.
     """

    parent_rate_plan_id: str
    adjust_percent: float
    kind: RatePlanCreateRequestDerivedKind | Unset = UNSET
    follows_restrictions: bool | Unset = True
    follows_closed: bool | Unset = True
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
            "parentRatePlanId": parent_rate_plan_id,
            "adjustPercent": adjust_percent,
        })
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
        parent_rate_plan_id = d.pop("parentRatePlanId")

        adjust_percent = d.pop("adjustPercent")

        _kind = d.pop("kind", UNSET)
        kind: RatePlanCreateRequestDerivedKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = RatePlanCreateRequestDerivedKind(_kind)




        follows_restrictions = d.pop("followsRestrictions", UNSET)

        follows_closed = d.pop("followsClosed", UNSET)

        follows_cancellation_policy = d.pop("followsCancellationPolicy", UNSET)

        rate_plan_create_request_derived = cls(
            parent_rate_plan_id=parent_rate_plan_id,
            adjust_percent=adjust_percent,
            kind=kind,
            follows_restrictions=follows_restrictions,
            follows_closed=follows_closed,
            follows_cancellation_policy=follows_cancellation_policy,
        )


        rate_plan_create_request_derived.additional_properties = d
        return rate_plan_create_request_derived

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
