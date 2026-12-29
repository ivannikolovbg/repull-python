from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.replace_seasonal_rule_group_body_pricing_rules_item_rule_type import ReplaceSeasonalRuleGroupBodyPricingRulesItemRuleType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReplaceSeasonalRuleGroupBodyPricingRulesItem")



@_attrs_define
class ReplaceSeasonalRuleGroupBodyPricingRulesItem:
    """ 
        Attributes:
            rule_type (ReplaceSeasonalRuleGroupBodyPricingRulesItemRuleType): `SEASONAL_ADJUSTMENT` raises or lowers the
                nightly price on the dates; `STAYED_AT_LEAST_X_DAYS` long-stay discount (supersedes weekly/monthly);
                `BOOKED_WITHIN_AT_MOST_X_DAYS` last minute; `BOOKED_BEYOND_AT_LEAST_X_DAYS` early bird.
            price_change (float): Negative lowers the price, positive raises it. Example: -15.
            price_change_type (str): As in Airbnb's examples, `PERCENT`. Not a closed list: Repull passes the value to
                Airbnb, which refuses one it does not take (`422 airbnb_rejected`). Example: PERCENT.
            threshold_one (int | None | Unset): Nights (length of stay) or days before check-in, per `ruleType`. Example:
                60.
     """

    rule_type: ReplaceSeasonalRuleGroupBodyPricingRulesItemRuleType
    price_change: float
    price_change_type: str
    threshold_one: int | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        rule_type = self.rule_type.value

        price_change = self.price_change

        price_change_type = self.price_change_type

        threshold_one: int | None | Unset
        if isinstance(self.threshold_one, Unset):
            threshold_one = UNSET
        else:
            threshold_one = self.threshold_one


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "ruleType": rule_type,
            "priceChange": price_change,
            "priceChangeType": price_change_type,
        })
        if threshold_one is not UNSET:
            field_dict["thresholdOne"] = threshold_one

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rule_type = ReplaceSeasonalRuleGroupBodyPricingRulesItemRuleType(d.pop("ruleType"))




        price_change = d.pop("priceChange")

        price_change_type = d.pop("priceChangeType")

        def _parse_threshold_one(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        threshold_one = _parse_threshold_one(d.pop("thresholdOne", UNSET))


        replace_seasonal_rule_group_body_pricing_rules_item = cls(
            rule_type=rule_type,
            price_change=price_change,
            price_change_type=price_change_type,
            threshold_one=threshold_one,
        )

        return replace_seasonal_rule_group_body_pricing_rules_item

