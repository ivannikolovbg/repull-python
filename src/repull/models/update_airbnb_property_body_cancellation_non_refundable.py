from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateAirbnbPropertyBodyCancellationNonRefundable")



@_attrs_define
class UpdateAirbnbPropertyBodyCancellationNonRefundable:
    """ 
        Attributes:
            enabled (bool | Unset):
            discount_percent (int | Unset):
     """

    enabled: bool | Unset = UNSET
    discount_percent: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        discount_percent = self.discount_percent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        discount_percent = d.pop("discountPercent", UNSET)

        update_airbnb_property_body_cancellation_non_refundable = cls(
            enabled=enabled,
            discount_percent=discount_percent,
        )


        update_airbnb_property_body_cancellation_non_refundable.additional_properties = d
        return update_airbnb_property_body_cancellation_non_refundable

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
