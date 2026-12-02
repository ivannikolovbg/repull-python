from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_create_property_request_property_cancellation_policy_free_cancellation_hours import ExpediaCreatePropertyRequestPropertyCancellationPolicyFreeCancellationHours
from ..types import UNSET, Unset






T = TypeVar("T", bound="ExpediaCreatePropertyRequestPropertyCancellationPolicy")



@_attrs_define
class ExpediaCreatePropertyRequestPropertyCancellationPolicy:
    """ `{ freeCancellationHours: 24 | 48 | 72 }` (after that, the first night is charged) or `{ nonRefundable: true }`.

        Attributes:
            free_cancellation_hours (ExpediaCreatePropertyRequestPropertyCancellationPolicyFreeCancellationHours | Unset):
            non_refundable (bool | Unset):
     """

    free_cancellation_hours: ExpediaCreatePropertyRequestPropertyCancellationPolicyFreeCancellationHours | Unset = UNSET
    non_refundable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        free_cancellation_hours: int | Unset = UNSET
        if not isinstance(self.free_cancellation_hours, Unset):
            free_cancellation_hours = self.free_cancellation_hours.value


        non_refundable = self.non_refundable


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if free_cancellation_hours is not UNSET:
            field_dict["freeCancellationHours"] = free_cancellation_hours
        if non_refundable is not UNSET:
            field_dict["nonRefundable"] = non_refundable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _free_cancellation_hours = d.pop("freeCancellationHours", UNSET)
        free_cancellation_hours: ExpediaCreatePropertyRequestPropertyCancellationPolicyFreeCancellationHours | Unset
        if isinstance(_free_cancellation_hours,  Unset):
            free_cancellation_hours = UNSET
        else:
            free_cancellation_hours = ExpediaCreatePropertyRequestPropertyCancellationPolicyFreeCancellationHours(_free_cancellation_hours)




        non_refundable = d.pop("nonRefundable", UNSET)

        expedia_create_property_request_property_cancellation_policy = cls(
            free_cancellation_hours=free_cancellation_hours,
            non_refundable=non_refundable,
        )


        expedia_create_property_request_property_cancellation_policy.additional_properties = d
        return expedia_create_property_request_property_cancellation_policy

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
