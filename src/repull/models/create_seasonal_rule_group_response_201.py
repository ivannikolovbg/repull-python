from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_seasonal_rule_group_response_201_pricing_model import CreateSeasonalRuleGroupResponse201PricingModel
from typing import cast

if TYPE_CHECKING:
  from ..models.create_seasonal_rule_group_response_201_data import CreateSeasonalRuleGroupResponse201Data





T = TypeVar("T", bound="CreateSeasonalRuleGroupResponse201")



@_attrs_define
class CreateSeasonalRuleGroupResponse201:
    """ 
        Attributes:
            data (CreateSeasonalRuleGroupResponse201Data): Airbnb's answer as Airbnb returns it, keys camelCased.
            account (str): The Airbnb account the groups belong to. Example: airbnb:11122233.
            pricing_model (CreateSeasonalRuleGroupResponse201PricingModel):
     """

    data: CreateSeasonalRuleGroupResponse201Data
    account: str
    pricing_model: CreateSeasonalRuleGroupResponse201PricingModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_seasonal_rule_group_response_201_data import CreateSeasonalRuleGroupResponse201Data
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
        from ..models.create_seasonal_rule_group_response_201_data import CreateSeasonalRuleGroupResponse201Data
        d = dict(src_dict)
        data = CreateSeasonalRuleGroupResponse201Data.from_dict(d.pop("data"))




        account = d.pop("account")

        pricing_model = CreateSeasonalRuleGroupResponse201PricingModel(d.pop("pricingModel"))




        create_seasonal_rule_group_response_201 = cls(
            data=data,
            account=account,
            pricing_model=pricing_model,
        )


        create_seasonal_rule_group_response_201.additional_properties = d
        return create_seasonal_rule_group_response_201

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
