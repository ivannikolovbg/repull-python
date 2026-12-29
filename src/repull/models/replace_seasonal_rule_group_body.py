from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.replace_seasonal_rule_group_body_pricing_rules_item import ReplaceSeasonalRuleGroupBodyPricingRulesItem





T = TypeVar("T", bound="ReplaceSeasonalRuleGroupBody")



@_attrs_define
class ReplaceSeasonalRuleGroupBody:
    """ 
        Example:
            {'title': 'Christmas week', 'color': 0, 'pricingRules': [{'ruleType': 'SEASONAL_ADJUSTMENT', 'priceChange': 20,
                'priceChangeType': 'PERCENT'}]}

        Attributes:
            title (None | str | Unset): Shown on the host's Airbnb multi-calendar together with `color`. If either is `null`
                the group is not shown there, but it still applies. Example: Christmas week.
            color (int | None | Unset): 0 Red, 1 Brown, 2 Orange, 3 Yellow, 4 Green, 5 Blue, 6 Purple, 7 Pink.
            pricing_rules (list[ReplaceSeasonalRuleGroupBodyPricingRulesItem] | Unset): The group's pricing rules. Of
                several rules of the same `ruleType`, Airbnb applies only the last one. On `pricingModel=los` only
                `BOOKED_WITHIN_AT_MOST_X_DAYS` and `BOOKED_BEYOND_AT_LEAST_X_DAYS` are accepted. Last-minute rules do not stack
                with length-of-stay rules.
     """

    title: None | str | Unset = UNSET
    color: int | None | Unset = UNSET
    pricing_rules: list[ReplaceSeasonalRuleGroupBodyPricingRulesItem] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.replace_seasonal_rule_group_body_pricing_rules_item import ReplaceSeasonalRuleGroupBodyPricingRulesItem
        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        color: int | None | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        pricing_rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pricing_rules, Unset):
            pricing_rules = []
            for pricing_rules_item_data in self.pricing_rules:
                pricing_rules_item = pricing_rules_item_data.to_dict()
                pricing_rules.append(pricing_rules_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if title is not UNSET:
            field_dict["title"] = title
        if color is not UNSET:
            field_dict["color"] = color
        if pricing_rules is not UNSET:
            field_dict["pricingRules"] = pricing_rules

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.replace_seasonal_rule_group_body_pricing_rules_item import ReplaceSeasonalRuleGroupBodyPricingRulesItem
        d = dict(src_dict)
        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_color(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        _pricing_rules = d.pop("pricingRules", UNSET)
        pricing_rules: list[ReplaceSeasonalRuleGroupBodyPricingRulesItem] | Unset = UNSET
        if _pricing_rules is not UNSET:
            pricing_rules = []
            for pricing_rules_item_data in _pricing_rules:
                pricing_rules_item = ReplaceSeasonalRuleGroupBodyPricingRulesItem.from_dict(pricing_rules_item_data)



                pricing_rules.append(pricing_rules_item)


        replace_seasonal_rule_group_body = cls(
            title=title,
            color=color,
            pricing_rules=pricing_rules,
        )

        return replace_seasonal_rule_group_body

