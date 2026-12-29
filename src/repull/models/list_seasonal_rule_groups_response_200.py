from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_seasonal_rule_groups_response_200_pricing_model import ListSeasonalRuleGroupsResponse200PricingModel
from typing import cast

if TYPE_CHECKING:
  from ..models.list_seasonal_rule_groups_response_200_data import ListSeasonalRuleGroupsResponse200Data





T = TypeVar("T", bound="ListSeasonalRuleGroupsResponse200")



@_attrs_define
class ListSeasonalRuleGroupsResponse200:
    """ 
        Attributes:
            data (ListSeasonalRuleGroupsResponse200Data): Airbnb's answer as Airbnb returns it, keys camelCased.
            account (str): The Airbnb account the groups belong to. Example: airbnb:11122233.
            pricing_model (ListSeasonalRuleGroupsResponse200PricingModel):
     """

    data: ListSeasonalRuleGroupsResponse200Data
    account: str
    pricing_model: ListSeasonalRuleGroupsResponse200PricingModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_seasonal_rule_groups_response_200_data import ListSeasonalRuleGroupsResponse200Data
        data = self.data.to_dict()

        account = self.account

        pricing_model = self.pricing_model.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
            "account": account,
            "pricingModel": pricing_model,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_seasonal_rule_groups_response_200_data import ListSeasonalRuleGroupsResponse200Data
        d = dict(src_dict)
        data = ListSeasonalRuleGroupsResponse200Data.from_dict(d.pop("data"))




        account = d.pop("account")

        pricing_model = ListSeasonalRuleGroupsResponse200PricingModel(d.pop("pricingModel"))




        list_seasonal_rule_groups_response_200 = cls(
            data=data,
            account=account,
            pricing_model=pricing_model,
        )


        list_seasonal_rule_groups_response_200.additional_properties = d
        return list_seasonal_rule_groups_response_200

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
