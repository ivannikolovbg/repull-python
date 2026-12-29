from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.delete_seasonal_rule_group_response_200_pricing_model import DeleteSeasonalRuleGroupResponse200PricingModel






T = TypeVar("T", bound="DeleteSeasonalRuleGroupResponse200")



@_attrs_define
class DeleteSeasonalRuleGroupResponse200:
    """ 
        Attributes:
            id (str):
            deleted (bool):  Example: True.
            account (str):  Example: airbnb:11122233.
            pricing_model (DeleteSeasonalRuleGroupResponse200PricingModel):
     """

    id: str
    deleted: bool
    account: str
    pricing_model: DeleteSeasonalRuleGroupResponse200PricingModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        deleted = self.deleted

        account = self.account

        pricing_model = self.pricing_model.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "deleted": deleted,
            "account": account,
            "pricingModel": pricing_model,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        deleted = d.pop("deleted")

        account = d.pop("account")

        pricing_model = DeleteSeasonalRuleGroupResponse200PricingModel(d.pop("pricingModel"))




        delete_seasonal_rule_group_response_200 = cls(
            id=id,
            deleted=deleted,
            account=account,
            pricing_model=pricing_model,
        )


        delete_seasonal_rule_group_response_200.additional_properties = d
        return delete_seasonal_rule_group_response_200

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
