from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_derived_type_0_kind_type_1 import RatePlanDerivedType0KindType1
from ..models.rate_plan_derived_type_0_kind_type_2_type_1 import RatePlanDerivedType0KindType2Type1
from ..models.rate_plan_derived_type_0_kind_type_3_type_1 import RatePlanDerivedType0KindType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RatePlanDerivedType0")



@_attrs_define
class RatePlanDerivedType0:
    """ 
        Attributes:
            parent_rate_plan_id (str | Unset):  Example: booking:69393571.
            adjust_percent (float | None | Unset): Price change against the parent in percent (-10 = 10% cheaper). Example:
                -10.
            kind (None | RatePlanDerivedType0KindType1 | RatePlanDerivedType0KindType2Type1 |
                RatePlanDerivedType0KindType3Type1 | Unset): Expedia: which kind of derived plan Partner Central made —
                `non_refundable` (sold to every traveler, non-refundable) or `package` (sold only in Expedia packages). Null on
                Booking.com.
            follows_restrictions (bool | Unset):
            follows_closed (bool | Unset):
            follows_cancellation_policy (bool | None | Unset):
     """

    parent_rate_plan_id: str | Unset = UNSET
    adjust_percent: float | None | Unset = UNSET
    kind: None | RatePlanDerivedType0KindType1 | RatePlanDerivedType0KindType2Type1 | RatePlanDerivedType0KindType3Type1 | Unset = UNSET
    follows_restrictions: bool | Unset = UNSET
    follows_closed: bool | Unset = UNSET
    follows_cancellation_policy: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        parent_rate_plan_id = self.parent_rate_plan_id

        adjust_percent: float | None | Unset
        if isinstance(self.adjust_percent, Unset):
            adjust_percent = UNSET
        else:
            adjust_percent = self.adjust_percent

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        elif isinstance(self.kind, RatePlanDerivedType0KindType1):
            kind = self.kind.value
        elif isinstance(self.kind, RatePlanDerivedType0KindType2Type1):
            kind = self.kind.value
        elif isinstance(self.kind, RatePlanDerivedType0KindType3Type1):
            kind = self.kind.value
        else:
            kind = self.kind

        follows_restrictions = self.follows_restrictions

        follows_closed = self.follows_closed

        follows_cancellation_policy: bool | None | Unset
        if isinstance(self.follows_cancellation_policy, Unset):
            follows_cancellation_policy = UNSET
        else:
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

        def _parse_adjust_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        adjust_percent = _parse_adjust_percent(d.pop("adjustPercent", UNSET))


        def _parse_kind(data: object) -> None | RatePlanDerivedType0KindType1 | RatePlanDerivedType0KindType2Type1 | RatePlanDerivedType0KindType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                kind_type_1 = RatePlanDerivedType0KindType1(data)



                return kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                kind_type_2_type_1 = RatePlanDerivedType0KindType2Type1(data)



                return kind_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                kind_type_3_type_1 = RatePlanDerivedType0KindType3Type1(data)



                return kind_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanDerivedType0KindType1 | RatePlanDerivedType0KindType2Type1 | RatePlanDerivedType0KindType3Type1 | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        follows_restrictions = d.pop("followsRestrictions", UNSET)

        follows_closed = d.pop("followsClosed", UNSET)

        def _parse_follows_cancellation_policy(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        follows_cancellation_policy = _parse_follows_cancellation_policy(d.pop("followsCancellationPolicy", UNSET))


        rate_plan_derived_type_0 = cls(
            parent_rate_plan_id=parent_rate_plan_id,
            adjust_percent=adjust_percent,
            kind=kind,
            follows_restrictions=follows_restrictions,
            follows_closed=follows_closed,
            follows_cancellation_policy=follows_cancellation_policy,
        )


        rate_plan_derived_type_0.additional_properties = d
        return rate_plan_derived_type_0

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
