from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_list_response_capabilities_expedia import RatePlanListResponseCapabilitiesExpedia





T = TypeVar("T", bound="RatePlanListResponseCapabilities")



@_attrs_define
class RatePlanListResponseCapabilities:
    """ Only when Partner Central does not offer linked plans on the listing's property right now.

        Attributes:
            expedia (RatePlanListResponseCapabilitiesExpedia | Unset):
     """

    expedia: RatePlanListResponseCapabilitiesExpedia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_list_response_capabilities_expedia import RatePlanListResponseCapabilitiesExpedia
        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if expedia is not UNSET:
            field_dict["expedia"] = expedia

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_list_response_capabilities_expedia import RatePlanListResponseCapabilitiesExpedia
        d = dict(src_dict)
        _expedia = d.pop("expedia", UNSET)
        expedia: RatePlanListResponseCapabilitiesExpedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = RatePlanListResponseCapabilitiesExpedia.from_dict(_expedia)




        rate_plan_list_response_capabilities = cls(
            expedia=expedia,
        )


        rate_plan_list_response_capabilities.additional_properties = d
        return rate_plan_list_response_capabilities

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
