from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem")



@_attrs_define
class RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem:
    """ 
        Attributes:
            code (str | Unset):
            booking_policy_code (int | Unset):
            description (str | Unset):
            on_property (bool | Unset):
     """

    code: str | Unset = UNSET
    booking_policy_code: int | Unset = UNSET
    description: str | Unset = UNSET
    on_property: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        booking_policy_code = self.booking_policy_code

        description = self.description

        on_property = self.on_property


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if booking_policy_code is not UNSET:
            field_dict["bookingPolicyCode"] = booking_policy_code
        if description is not UNSET:
            field_dict["description"] = description
        if on_property is not UNSET:
            field_dict["onProperty"] = on_property

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        booking_policy_code = d.pop("bookingPolicyCode", UNSET)

        description = d.pop("description", UNSET)

        on_property = d.pop("onProperty", UNSET)

        rate_plan_catalog_response_data_channels_item_cancellation_policies_item = cls(
            code=code,
            booking_policy_code=booking_policy_code,
            description=description,
            on_property=on_property,
        )


        rate_plan_catalog_response_data_channels_item_cancellation_policies_item.additional_properties = d
        return rate_plan_catalog_response_data_channels_item_cancellation_policies_item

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
